from __future__ import annotations

from fastapi import APIRouter, Header
from pydantic import BaseModel

from app.core.errors import AppError
from app.core.responses import success_response
from auth.authz.router import _session_user
from auth.service import AuthenticationService
from feedback.service import FeedbackService


class FeedbackPayload(BaseModel):
    answer_ref: str
    rating_stars: float | None = None
    tags: list[str] = []
    comment: str | None = None


def create_feedback_router(auth_service: AuthenticationService, feedback_service: FeedbackService) -> APIRouter:
    router = APIRouter(prefix="/api/feedback", tags=["feedback"])

    @router.post("")
    async def submit(payload: FeedbackPayload, authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        try:
            record = feedback_service.submit(
                requester,
                answer_ref=payload.answer_ref,
                rating_stars=payload.rating_stars,
                tags=payload.tags,
                comment=payload.comment,
            )
        except ValueError as exc:
            raise AppError("validation_failed", str(exc)) from exc
        return success_response({"feedback": record.__dict__})

    return router
