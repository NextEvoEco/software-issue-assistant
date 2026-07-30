"""Admin user management endpoints (lock/unlock for O01)."""

from __future__ import annotations

from datetime import timedelta
from typing import Annotated, Optional

from fastapi import APIRouter, Depends, HTTPException, Request, status
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.api.dependencies import require_role
from app.core.config import get_settings
from app.db.session import get_db
from app.models.base import utcnow
from app.models.user import User
from app.services.audit_service import log_event

router = APIRouter(prefix="/admin/users", tags=["admin-users"])
settings = get_settings()


class LockRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    locked: bool


class LockResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True, ser_json_by_alias=True)

    id: str
    locked: bool
    locked_until: Optional[str] = Field(default=None, alias="lockedUntil")


def _client_meta(request: Request) -> tuple[Optional[str], Optional[str]]:
    forwarded = request.headers.get("x-forwarded-for")
    ip = forwarded.split(",")[0].strip() if forwarded else (request.client.host if request.client else None)
    return ip, request.headers.get("user-agent")


@router.patch("/{user_id}/lock", response_model=LockResponse)
async def set_user_lock(
    user_id: str,
    body: LockRequest,
    request: Request,
    db: Annotated[AsyncSession, Depends(get_db)],
    admin: Annotated[User, Depends(require_role("admin"))],
) -> LockResponse:
    result = await db.execute(
        select(User).options(selectinload(User.roles)).where(User.id == user_id)
    )
    user = result.scalar_one_or_none()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    ip, ua = _client_meta(request)
    if body.locked:
        user.locked = True
        user.locked_until = utcnow() + timedelta(minutes=settings.login_lockout_minutes)
        action = "login_locked"
    else:
        user.locked = False
        user.locked_until = None
        user.failed_login_attempts = 0
        action = "login_unlocked"

    await log_event(
        db,
        action=action,
        status="success",
        user_id=admin.id,
        target_user_id=user.id,
        ip_address=ip,
        user_agent=ua,
        details={"manual": True, "locked": body.locked},
    )
    await db.commit()
    return LockResponse(
        id=user.id,
        locked=user.locked,
        lockedUntil=user.locked_until.isoformat() if user.locked_until else None,
    )
