"""Answer feedback endpoints."""

from __future__ import annotations

from typing import Annotated, Optional

from fastapi import APIRouter, Depends, Header
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies import CurrentUser
from app.db.session import get_db
from app.schemas.feedback import FeedbackSubmitRequest
from app.services.feedback_service import FeedbackService

router = APIRouter(prefix="/answers", tags=["feedback"])


@router.post("/{answer_id}/rating")
async def submit_rating(
    answer_id: str,
    body: FeedbackSubmitRequest,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
    idempotency_key: Annotated[Optional[str], Header(alias="Idempotency-Key")] = None,
) -> dict:
    service = FeedbackService(db)
    return await service.submit(
        owner_id=current_user.id,
        answer_id=answer_id,
        rating=body.rating,
        tags=body.tags,
        comment=body.comment,
        idempotency_key=body.idempotencyKey or idempotency_key,
    )


@router.get("/{answer_id}/rating")
async def get_rating(
    answer_id: str,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
) -> dict:
    service = FeedbackService(db)
    return await service.get(owner_id=current_user.id, answer_id=answer_id)
