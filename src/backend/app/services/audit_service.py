"""Minimal audit logging used by auth flows (expanded in t06)."""

from __future__ import annotations

import json
from typing import Any, Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.audit_log import AuditLog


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
    safe_details = None
    if details:
        # Never persist secrets
        blocked = {"password", "currentPassword", "newPassword", "accessToken", "refreshToken", "token"}
        safe = {k: v for k, v in details.items() if k not in blocked}
        safe_details = json.dumps(safe, ensure_ascii=False)

    entry = AuditLog(
        action=action,
        status=status,
        user_id=user_id,
        target_user_id=target_user_id,
        ip_address=ip_address,
        user_agent=user_agent,
        details=safe_details,
    )
    db.add(entry)
    await db.flush()
    return entry
