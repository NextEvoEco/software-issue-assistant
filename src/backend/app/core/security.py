"""Password hashing, JWT tokens, and related security helpers."""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Any, Iterable, Sequence
from uuid import uuid4

import bcrypt
import jwt
from jwt import ExpiredSignatureError, InvalidTokenError

from app.core.config import get_settings


SPECIAL_CHAR_PATTERN = re.compile(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>\/?`~]")
TOKEN_TYPE_ACCESS = "access"
TOKEN_TYPE_REFRESH = "refresh"


@dataclass(frozen=True)
class PasswordValidationResult:
    """Result of password strength validation."""

    is_valid: bool
    errors: tuple[str, ...]

    def raise_for_invalid(self) -> None:
        if not self.is_valid:
            raise ValueError("; ".join(self.errors))


@dataclass(frozen=True)
class TokenPayload:
    """Decoded JWT claims used by the auth layer."""

    sub: str
    email: str
    roles: list[str]
    type: str
    jti: str
    exp: datetime
    raw: dict[str, Any]


def hash_password(password: str) -> str:
    """Hash a password with bcrypt using configured rounds."""
    settings = get_settings()
    rounds = settings.password_bcrypt_rounds
    if rounds < 10 or rounds > 12:
        rounds = 12
    salt = bcrypt.gensalt(rounds=rounds)
    hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Return True when the plain password matches the bcrypt hash."""
    if not plain_password or not hashed_password:
        return False
    try:
        return bcrypt.checkpw(
            plain_password.encode("utf-8"),
            hashed_password.encode("utf-8"),
        )
    except (ValueError, TypeError):
        return False


def validate_password_strength(password: str) -> PasswordValidationResult:
    """Validate password against configured complexity policy."""
    settings = get_settings()
    min_length = settings.password_min_length
    errors: list[str] = []

    if len(password) < min_length:
        errors.append(f"Password must be at least {min_length} characters long")
    if not re.search(r"[A-Z]", password):
        errors.append("Password must contain at least one uppercase letter")
    if not re.search(r"[a-z]", password):
        errors.append("Password must contain at least one lowercase letter")
    if not re.search(r"\d", password):
        errors.append("Password must contain at least one digit")
    if not SPECIAL_CHAR_PATTERN.search(password):
        errors.append("Password must contain at least one special character")

    return PasswordValidationResult(is_valid=not errors, errors=tuple(errors))


def check_password_reuse(
    new_password: str,
    password_history: Sequence[str] | Iterable[str],
) -> bool:
    """
    Return True when new_password is NOT present in history.

    `password_history` should contain the most recent password hashes
    (including the current password hash when changing passwords).
    """
    for previous_hash in password_history:
        if previous_hash and verify_password(new_password, previous_hash):
            return False
    return True


def ensure_password_allowed(
    new_password: str,
    password_history: Sequence[str] | Iterable[str] | None = None,
) -> None:
    """Raise ValueError when password fails strength or reuse checks."""
    result = validate_password_strength(new_password)
    result.raise_for_invalid()
    if password_history is not None and not check_password_reuse(
        new_password, password_history
    ):
        raise ValueError("Password must not match any of the last 5 passwords")


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


def create_access_token(
    data: dict[str, Any],
    expires_delta: timedelta | None = None,
) -> str:
    """Create a signed JWT access token containing user_id, email, and roles."""
    settings = get_settings()
    expire = _utcnow() + (
        expires_delta
        if expires_delta is not None
        else timedelta(minutes=settings.access_token_expire_minutes)
    )
    payload = {
        "sub": data["user_id"],
        "email": data["email"],
        "roles": list(data.get("roles", [])),
        "type": TOKEN_TYPE_ACCESS,
        "jti": data.get("jti", str(uuid4())),
        "exp": expire,
        "iat": _utcnow(),
    }
    return jwt.encode(payload, settings.jwt_secret_key, algorithm=settings.jwt_algorithm)


def create_refresh_token(
    data: dict[str, Any],
    expires_delta: timedelta | None = None,
) -> str:
    """Create a signed JWT refresh token (to be stored in an HttpOnly cookie)."""
    settings = get_settings()
    expire = _utcnow() + (
        expires_delta
        if expires_delta is not None
        else timedelta(days=settings.refresh_token_expire_days)
    )
    payload = {
        "sub": data["user_id"],
        "email": data.get("email", ""),
        "roles": list(data.get("roles", [])),
        "type": TOKEN_TYPE_REFRESH,
        "jti": data.get("jti", str(uuid4())),
        "exp": expire,
        "iat": _utcnow(),
    }
    return jwt.encode(payload, settings.jwt_secret_key, algorithm=settings.jwt_algorithm)


def verify_token(
    token: str,
    *,
    expected_type: str | None = None,
) -> dict[str, Any]:
    """
    Verify and decode a JWT.

    Raises jwt.ExpiredSignatureError or jwt.InvalidTokenError on failure.
    """
    settings = get_settings()
    payload = jwt.decode(
        token,
        settings.jwt_secret_key,
        algorithms=[settings.jwt_algorithm],
    )
    if expected_type and payload.get("type") != expected_type:
        raise InvalidTokenError(f"Unexpected token type: {payload.get('type')}")
    return payload


def decode_token_payload(
    token: str,
    *,
    expected_type: str | None = None,
) -> TokenPayload:
    """Decode a token into a structured payload object."""
    payload = verify_token(token, expected_type=expected_type)
    exp_raw = payload["exp"]
    exp = (
        datetime.fromtimestamp(exp_raw, tz=timezone.utc)
        if isinstance(exp_raw, (int, float))
        else exp_raw
    )
    return TokenPayload(
        sub=str(payload["sub"]),
        email=str(payload.get("email", "")),
        roles=list(payload.get("roles", [])),
        type=str(payload.get("type", "")),
        jti=str(payload.get("jti", "")),
        exp=exp,
        raw=payload,
    )


def refresh_token_cookie_params() -> dict[str, Any]:
    """Return Set-Cookie parameters for the refresh token."""
    settings = get_settings()
    return {
        "key": settings.refresh_token_cookie_name,
        "httponly": True,
        "secure": settings.cookie_secure,
        "samesite": settings.cookie_samesite,
        "max_age": settings.refresh_token_expire_days * 24 * 60 * 60,
        "path": "/api/auth",
    }
