"""Authentication business logic."""

from __future__ import annotations

import json
import secrets
from datetime import timedelta
from typing import Any, Optional
from uuid import uuid4

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.config import get_settings
from app.core.security import (
    TOKEN_TYPE_ACCESS,
    TOKEN_TYPE_REFRESH,
    create_access_token,
    create_refresh_token,
    decode_token_payload,
    ensure_password_allowed,
    hash_password,
    verify_password,
)
from app.models.base import utcnow
from app.models.password_reset import PasswordResetToken
from app.models.user import User
from app.schemas.auth import UserPublic
from app.services.audit_service import log_event
from app.services.token_service import is_token_revoked, revoke_token


settings = get_settings()


def _user_public(user: User) -> UserPublic:
    return UserPublic(
        id=user.id,
        email=user.email,
        displayName=user.display_name,
        roles=user.role_names(),
        locale=user.locale,
        theme=user.theme,
        avatarUrl=user.avatar_url,
    )


def _password_history_list(user: User) -> list[str]:
    if not user.password_history:
        return [user.password_hash]
    try:
        history = json.loads(user.password_history)
        if isinstance(history, list):
            return [user.password_hash, *[h for h in history if isinstance(h, str)]]
    except json.JSONDecodeError:
        pass
    return [user.password_hash]


def _store_password_history(user: User, previous_hash: str) -> None:
    history = []
    if user.password_history:
        try:
            loaded = json.loads(user.password_history)
            if isinstance(loaded, list):
                history = [h for h in loaded if isinstance(h, str)]
        except json.JSONDecodeError:
            history = []
    history.insert(0, previous_hash)
    user.password_history = json.dumps(history[: settings.password_history_count])


async def get_user_by_email(db: AsyncSession, email: str) -> Optional[User]:
    result = await db.execute(
        select(User).options(selectinload(User.roles)).where(User.email == email.lower())
    )
    return result.scalar_one_or_none()


async def authenticate_user(
    db: AsyncSession,
    *,
    email: str,
    password: str,
    ip_address: Optional[str] = None,
    user_agent: Optional[str] = None,
) -> tuple[User, str, str]:
    """
    Validate credentials and return (user, access_token, refresh_token).

    Raises HTTPException on failure.
    """
    user = await get_user_by_email(db, email)
    if user is None:
        await log_event(
            db,
            action="login_failed",
            status="failure",
            ip_address=ip_address,
            user_agent=user_agent,
            details={"email": email, "reason": "user_not_found"},
        )
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")

    if user.is_currently_locked():
        minutes = settings.login_lockout_minutes
        if user.locked_until:
            remaining = max(int((user.locked_until - utcnow()).total_seconds() // 60) + 1, 1)
            minutes = remaining
        await log_event(
            db,
            action="login_failed",
            status="failure",
            user_id=user.id,
            ip_address=ip_address,
            user_agent=user_agent,
            details={"reason": "account_locked"},
        )
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"Account is locked. Please retry in {minutes} minutes",
        )

    # Auto-unlock if lock window expired
    if user.locked and not user.is_currently_locked():
        user.locked = False
        user.locked_until = None
        user.failed_login_attempts = 0
        await log_event(
            db,
            action="login_unlocked",
            status="success",
            user_id=user.id,
            ip_address=ip_address,
            user_agent=user_agent,
            details={"reason": "lockout_expired"},
        )

    if not user.is_active:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Account is inactive")

    if not verify_password(password, user.password_hash):
        user.failed_login_attempts += 1
        user.last_failed_login_at = utcnow()
        locked_now = False
        if user.failed_login_attempts >= settings.login_max_attempts:
            user.locked = True
            user.locked_until = utcnow() + timedelta(minutes=settings.login_lockout_minutes)
            locked_now = True
            await log_event(
                db,
                action="login_locked",
                status="failure",
                user_id=user.id,
                ip_address=ip_address,
                user_agent=user_agent,
                details={"attempts": user.failed_login_attempts},
            )
        await log_event(
            db,
            action="login_failed",
            status="failure",
            user_id=user.id,
            ip_address=ip_address,
            user_agent=user_agent,
            details={"attempts": user.failed_login_attempts, "locked": locked_now},
        )
        await db.commit()
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")

    user.failed_login_attempts = 0
    user.locked = False
    user.locked_until = None
    user.last_login_at = utcnow()

    token_data = {
        "user_id": user.id,
        "email": user.email,
        "roles": user.role_names(),
    }
    access_token = create_access_token(token_data)
    refresh_token = create_refresh_token(token_data)

    await log_event(
        db,
        action="login_success",
        status="success",
        user_id=user.id,
        ip_address=ip_address,
        user_agent=user_agent,
    )
    await db.commit()
    await db.refresh(user)
    return user, access_token, refresh_token


async def refresh_access_token(
    db: AsyncSession,
    *,
    refresh_token: str,
    ip_address: Optional[str] = None,
    user_agent: Optional[str] = None,
) -> tuple[str, str]:
    try:
        payload = decode_token_payload(refresh_token, expected_type=TOKEN_TYPE_REFRESH)
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token",
        ) from exc

    if await is_token_revoked(db, payload.jti):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Refresh token revoked")

    result = await db.execute(
        select(User).options(selectinload(User.roles)).where(User.id == payload.sub)
    )
    user = result.scalar_one_or_none()
    if user is None or not user.is_active or user.is_currently_locked():
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token")

    # Rotate refresh token: revoke old, issue new pair
    await revoke_token(
        db,
        jti=payload.jti,
        token_type=TOKEN_TYPE_REFRESH,
        expires_at=payload.exp,
        user_id=user.id,
        reason="refresh_rotation",
    )

    token_data = {
        "user_id": user.id,
        "email": user.email,
        "roles": user.role_names(),
    }
    new_access = create_access_token(token_data)
    new_refresh = create_refresh_token(token_data)
    await log_event(
        db,
        action="token_refresh",
        status="success",
        user_id=user.id,
        ip_address=ip_address,
        user_agent=user_agent,
    )
    await db.commit()
    return new_access, new_refresh


async def logout_user(
    db: AsyncSession,
    *,
    access_token: Optional[str],
    refresh_token: Optional[str],
    user_id: Optional[str] = None,
    ip_address: Optional[str] = None,
    user_agent: Optional[str] = None,
) -> None:
    for token, expected in ((access_token, TOKEN_TYPE_ACCESS), (refresh_token, TOKEN_TYPE_REFRESH)):
        if not token:
            continue
        try:
            payload = decode_token_payload(token, expected_type=expected)
        except Exception:
            continue
        await revoke_token(
            db,
            jti=payload.jti,
            token_type=expected,
            expires_at=payload.exp,
            user_id=payload.sub,
            reason="logout",
        )
        user_id = user_id or payload.sub

    await log_event(
        db,
        action="logout",
        status="success",
        user_id=user_id,
        ip_address=ip_address,
        user_agent=user_agent,
    )
    await db.commit()


async def change_password(
    db: AsyncSession,
    *,
    user: User,
    current_password: str,
    new_password: str,
    ip_address: Optional[str] = None,
    user_agent: Optional[str] = None,
) -> None:
    if not verify_password(current_password, user.password_hash):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Current password is incorrect")

    try:
        ensure_password_allowed(new_password, _password_history_list(user))
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(exc)) from exc

    previous = user.password_hash
    user.password_hash = hash_password(new_password)
    _store_password_history(user, previous)
    user.must_change_password = False
    await log_event(
        db,
        action="password_changed",
        status="success",
        user_id=user.id,
        ip_address=ip_address,
        user_agent=user_agent,
    )
    await db.commit()


async def request_password_reset(
    db: AsyncSession,
    *,
    email: str,
    ip_address: Optional[str] = None,
    user_agent: Optional[str] = None,
) -> dict[str, Any]:
    """
    Create a one-time reset token (10 minutes).

    Always returns a generic success message. In development, includes the
    plaintext token for local testing (never log/store plaintext in DB).
    """
    user = await get_user_by_email(db, email)
    response: dict[str, Any] = {
        "success": True,
        "message": "If the account exists, a reset email has been sent",
    }
    if user is None:
        await log_event(
            db,
            action="password_reset_requested",
            status="failure",
            ip_address=ip_address,
            user_agent=user_agent,
            details={"email": email, "reason": "user_not_found"},
        )
        await db.commit()
        return response

    raw_token = secrets.token_urlsafe(32)
    token_row = PasswordResetToken(
        id=str(uuid4()),
        user_id=user.id,
        token_hash=hash_password(raw_token),
        expires_at=utcnow() + timedelta(minutes=10),
    )
    db.add(token_row)
    await log_event(
        db,
        action="password_reset_requested",
        status="success",
        user_id=user.id,
        ip_address=ip_address,
        user_agent=user_agent,
    )
    await db.commit()

    if settings.is_development:
        # Simulated email delivery for local validation
        response["dev_reset_token"] = raw_token
    return response


def to_public_user(user: User) -> UserPublic:
    return _user_public(user)
