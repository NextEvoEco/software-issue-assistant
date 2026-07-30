"""Token blacklist service for logout / revocation."""

from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.token_blacklist import TokenBlacklist


async def is_token_revoked(db: AsyncSession, jti: str) -> bool:
    result = await db.execute(select(TokenBlacklist.id).where(TokenBlacklist.jti == jti))
    return result.scalar_one_or_none() is not None


async def revoke_token(
    db: AsyncSession,
    *,
    jti: str,
    token_type: str,
    expires_at: datetime,
    user_id: str | None = None,
    reason: str | None = "logout",
) -> TokenBlacklist:
    existing = await db.execute(select(TokenBlacklist).where(TokenBlacklist.jti == jti))
    row = existing.scalar_one_or_none()
    if row is not None:
        return row

    if expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)

    entry = TokenBlacklist(
        jti=jti,
        token_type=token_type,
        user_id=user_id,
        expires_at=expires_at,
        reason=reason,
    )
    db.add(entry)
    await db.flush()
    return entry
