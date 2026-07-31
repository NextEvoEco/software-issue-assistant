"""Answer feedback endpoints."""

from __future__ import annotations

from typing import Annotated, Optional

from fastapi import APIRouter, Depends, Header, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies import CurrentUser
from app.db.session import get_db
from app.models.feedback_enums import AssessmentStatus
from app.repositories.feedback_repository import (
    AnswerRepository,
    AssessmentRepository,
    FeedbackRepository,
)
from app.schemas.feedback import FeedbackSubmitRequest
from app.services.assessment_job_service import enqueue_assessment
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


@router.get("/{answer_id}/assessment")
async def get_assessment(
    answer_id: str,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
) -> dict:
    service = FeedbackService(db)
    payload = await service.get(owner_id=current_user.id, answer_id=answer_id)
    return {
        "answerId": answer_id,
        "feedbackId": payload["id"],
        "assessmentStatus": payload["assessmentStatus"],
        "assessment": payload["assessment"],
    }


@router.post("/{answer_id}/assessment/retry")
async def retry_assessment(
    answer_id: str,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
) -> dict:
    answers = AnswerRepository(db)
    feedbacks = FeedbackRepository(db)
    assessments = AssessmentRepository(db)

    answer = await answers.get_by_id(answer_id, current_user.id)
    if answer is None:
        raise HTTPException(status_code=404, detail="Answer not found")
    feedback = await feedbacks.get_by_answer(answer_id, current_user.id)
    if feedback is None:
        raise HTTPException(status_code=404, detail="Feedback not found")
    assessment = await assessments.get_by_feedback(feedback.id, current_user.id)
    if assessment is None:
        raise HTTPException(status_code=404, detail="Assessment not found")
    if assessment.status == AssessmentStatus.SUCCESS.value:
        return {
            "answerId": answer_id,
            "feedbackId": feedback.id,
            "assessmentStatus": assessment.status,
            "assessment": {
                "status": assessment.status,
                "overall": assessment.overall,
                "dimensions": {
                    "relevance": assessment.relevance,
                    "accuracy": assessment.accuracy,
                    "completeness": assessment.completeness,
                    "traceability": assessment.traceability,
                    "actionability": assessment.actionability,
                },
                "notes": assessment.notes,
                "error": assessment.error_message,
            },
        }
    if assessment.attempt_count >= 3 and assessment.status == AssessmentStatus.FAILURE.value:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Assessment retry limit reached",
        )

    assessment.status = AssessmentStatus.PENDING.value
    assessment.error_message = None
    feedback.assessment_status = AssessmentStatus.PENDING.value
    await db.commit()
    enqueue_assessment(feedback.id, current_user.id)
    return {
        "answerId": answer_id,
        "feedbackId": feedback.id,
        "assessmentStatus": AssessmentStatus.PENDING.value,
        "assessment": {
            "status": AssessmentStatus.PENDING.value,
            "overall": None,
            "dimensions": {
                "relevance": None,
                "accuracy": None,
                "completeness": None,
                "traceability": None,
                "actionability": None,
            },
            "notes": None,
            "error": None,
        },
    }
