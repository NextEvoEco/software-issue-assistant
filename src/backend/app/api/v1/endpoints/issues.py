"""Structured issue endpoints."""

from __future__ import annotations

from typing import Annotated, Optional

from fastapi import APIRouter, Depends, Header
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies import CurrentUser
from app.db.session import get_db
from app.schemas.issue import IssueCreateRequest
from app.services.issue_service import IssueService

router = APIRouter(tags=["issues"])


@router.get("/answers/{answer_id}/issue-preview")
async def preview_issue(
    answer_id: str,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
) -> dict:
    service = IssueService(db)
    return await service.preview(owner_id=current_user.id, answer_id=answer_id)


@router.post("/answers/{answer_id}/issues")
async def create_issue(
    answer_id: str,
    body: IssueCreateRequest,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
    idempotency_key: Annotated[Optional[str], Header(alias="Idempotency-Key")] = None,
) -> dict:
    service = IssueService(db)
    return await service.create(
        owner_id=current_user.id,
        answer_id=answer_id,
        title=body.title,
        issue_type=body.type,
        severity=body.severity,
        status_value=body.status,
        fields=body.fields,
        idempotency_key=body.idempotencyKey or idempotency_key,
    )
