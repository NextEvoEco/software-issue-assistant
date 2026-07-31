"""Audit logging service for authentication and admin events."""

from __future__ import annotations

import asyncio
import json
import logging
from enum import StrEnum
from typing import Any, Optional

from sqlalchemy import Select, desc, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.audit_log import AuditLog

logger = logging.getLogger(__name__)

SENSITIVE_KEYS = {
    "password",
    "currentPassword",
    "newPassword",
    "current_password",
    "new_password",
    "accessToken",
    "refreshToken",
    "token",
    "authorization",
}


class AuditAction(StrEnum):
    LOGIN_SUCCESS = "login_success"
    LOGIN_FAILED = "login_failed"
    LOGIN_LOCKED = "login_locked"
    LOGIN_UNLOCKED = "login_unlocked"
    PASSWORD_CHANGED = "password_changed"
    PASSWORD_RESET_REQUESTED = "password_reset_requested"
    LOGOUT = "logout"
    TOKEN_REFRESH = "token_refresh"


def sanitize_details(details: Optional[dict[str, Any]]) -> Optional[str]:
    if not details:
        return None
    safe = {k: v for k, v in details.items() if k not in SENSITIVE_KEYS}
    # Never include values that look like bearer tokens
    for key, value in list(safe.items()):
        if isinstance(value, str) and value.lower().startswith("bearer "):
            safe.pop(key, None)
    return json.dumps(safe, ensure_ascii=False)


async def log_event(
    db: AsyncSession,
    *,
    action: str,
    status: str = "success",
    user_id: Optional[str] = None,
    target_user_id: Optional[str] = None,
    ip_address: Optional[str] = None,
    user_agent: Optional[str] = None,
    details: Optional[dict[str, Any]] = None,
) -> AuditLog:
    """
    Persist an audit event.

    The write is flushed with the caller's transaction so auth flows remain
    consistent; callers may optionally schedule follow-up work via
    `schedule_audit_log` when they need fire-and-forget behavior.
    """
    entry = AuditLog(
        action=action,
        status=status,
        user_id=user_id,
        target_user_id=target_user_id,
        ip_address=ip_address,
        user_agent=user_agent,
        details=sanitize_details(details),
    )
    db.add(entry)
    await db.flush()
    return entry


def schedule_audit_log(coro) -> None:
    """Fire-and-forget helper that does not block the request if a loop is running."""
    try:
        loop = asyncio.get_running_loop()
        loop.create_task(coro)
    except RuntimeError:
        logger.debug("No running loop for async audit scheduling")


async def list_events(
    db: AsyncSession,
    *,
    action: Optional[str] = None,
    user_id: Optional[str] = None,
    limit: int = 50,
    offset: int = 0,
) -> list[AuditLog]:
    stmt: Select[tuple[AuditLog]] = select(AuditLog).order_by(desc(AuditLog.timestamp))
    if action:
        stmt = stmt.where(AuditLog.action == action)
    if user_id:
        stmt = stmt.where(AuditLog.user_id == user_id)
    stmt = stmt.offset(offset).limit(limit)
    result = await db.execute(stmt)
    return list(result.scalars().all())
