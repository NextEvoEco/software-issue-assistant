"""Feedback submission and read services."""

from __future__ import annotations

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.feedback_enums import ALLOWED_FEEDBACK_TAGS
from app.repositories.feedback_repository import (
    AnswerRepository,
    AssessmentRepository,
    FeedbackRepository,
)
from app.services.assessment_job_service import enqueue_assessment
from app.services.audit_service import log_event


class FeedbackService:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session
        self._answers = AnswerRepository(session)
        self._feedback = FeedbackRepository(session)
        self._assessments = AssessmentRepository(session)

    async def submit(
        self,
        *,
        owner_id: str,
        answer_id: str,
        rating: int,
        tags: list[str],
        comment: str | None,
        idempotency_key: str | None = None,
    ) -> dict:
        if rating < 1 or rating > 10:
            raise HTTPException(status_code=422, detail="rating must be between 1 and 10")
        if comment is not None and len(comment) > 500:
            raise HTTPException(status_code=422, detail="comment must be at most 500 characters")
        invalid_tags = [tag for tag in tags if tag not in ALLOWED_FEEDBACK_TAGS]
        if invalid_tags:
            raise HTTPException(status_code=422, detail=f"Invalid tags: {', '.join(invalid_tags)}")

        if idempotency_key:
            existing_by_key = await self._feedback.get_by_idempotency(idempotency_key)
            if existing_by_key is not None:
                if existing_by_key.owner_id != owner_id:
                    raise HTTPException(
                        status_code=status.HTTP_409_CONFLICT,
                        detail="Idempotency key already used",
                    )
                return await self._serialize(existing_by_key, owner_id)

        answer = await self._answers.get_by_id(answer_id, owner_id)
        if answer is None:
            raise HTTPException(status_code=404, detail="Answer not found")
        if answer.response_type != "Software Issue Assistant":
            raise HTTPException(
                status_code=400,
                detail="Feedback is only allowed for supported Software Issue Assistant answers",
            )

        existing = await self._feedback.get_by_answer(answer_id, owner_id)
        if existing is not None:
            return await self._serialize(existing, owner_id)

        feedback = await self._feedback.create(
            owner_id=owner_id,
            answer_id=answer_id,
            rating=rating,
            tags=tags,
            comment=comment,
            idempotency_key=idempotency_key,
        )
        await self._assessments.create_pending(feedback_id=feedback.id, owner_id=owner_id)
        await log_event(
            self._session,
            action="feedback_submitted",
            user_id=owner_id,
            details={"answerId": answer_id, "feedbackId": feedback.id, "rating": rating},
        )
        await self._session.commit()

        # Feedback is already durable; enqueue failure must not roll it back.
        enqueue_assessment(feedback.id, owner_id)
        return await self._serialize(feedback, owner_id)

    async def get(self, *, owner_id: str, answer_id: str) -> dict:
        answer = await self._answers.get_by_id(answer_id, owner_id)
        if answer is None:
            raise HTTPException(status_code=404, detail="Answer not found")
        feedback = await self._feedback.get_by_answer(answer_id, owner_id)
        if feedback is None:
            raise HTTPException(status_code=404, detail="Feedback not found")
        return await self._serialize(feedback, owner_id)

    async def _serialize(self, feedback, owner_id: str) -> dict:
        assessment = await self._assessments.get_by_feedback(feedback.id, owner_id)
        return {
            "id": feedback.id,
            "answerId": feedback.answer_id,
            "rating": feedback.rating,
            "tags": self._feedback.tags_list(feedback),
            "comment": feedback.comment,
            "assessmentStatus": feedback.assessment_status,
            "assessment": None
            if assessment is None
            else {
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
            "createdAt": feedback.created_at.isoformat() if feedback.created_at else None,
        }
