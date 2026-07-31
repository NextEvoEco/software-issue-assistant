"""Background AI self-assessment worker."""

from __future__ import annotations

import asyncio
import logging

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from app.db.session import AsyncSessionLocal
from app.models.feedback_enums import AssessmentStatus
from app.repositories.feedback_repository import (
    AnswerRepository,
    AssessmentRepository,
    FeedbackRepository,
)
from app.services.assessment_scorer import (
    AssessmentInput,
    parse_answer_payload,
    score_assessment,
)
from app.services.audit_service import log_event

logger = logging.getLogger(__name__)

MAX_ATTEMPTS = 3
ASSESSMENT_TIMEOUT_SECONDS = 5.0


class AssessmentWorker:
    def __init__(
        self,
        session_factory: async_sessionmaker[AsyncSession] | None = None,
        *,
        timeout_seconds: float = ASSESSMENT_TIMEOUT_SECONDS,
        max_attempts: int = MAX_ATTEMPTS,
        force_fail: bool = False,
    ) -> None:
        self._session_factory = session_factory or AsyncSessionLocal
        self._timeout = timeout_seconds
        self._max_attempts = max_attempts
        self._force_fail = force_fail

    async def run(self, feedback_id: str, owner_id: str) -> None:
        async with self._session_factory() as session:
            feedbacks = FeedbackRepository(session)
            assessments = AssessmentRepository(session)
            answers = AnswerRepository(session)

            feedback = await feedbacks.get_by_id(feedback_id, owner_id)
            if feedback is None:
                return

            assessment = await assessments.get_by_feedback(feedback_id, owner_id)
            if assessment is None:
                assessment = await assessments.create_pending(
                    feedback_id=feedback_id, owner_id=owner_id
                )

            if assessment.status == AssessmentStatus.SUCCESS.value:
                return

            if assessment.attempt_count >= self._max_attempts:
                assessment.status = AssessmentStatus.FAILURE.value
                assessment.error_message = assessment.error_message or "Max assessment attempts exceeded"
                feedback.assessment_status = AssessmentStatus.FAILURE.value
                await session.commit()
                return

            assessment.status = AssessmentStatus.RUNNING.value
            assessment.attempt_count += 1
            feedback.assessment_status = AssessmentStatus.RUNNING.value
            await session.commit()

            answer = await answers.get_by_id(feedback.answer_id, owner_id)
            if answer is None:
                assessment.status = AssessmentStatus.FAILURE.value
                assessment.error_message = "Answer snapshot missing"
                feedback.assessment_status = AssessmentStatus.FAILURE.value
                await session.commit()
                return

            try:
                result = await asyncio.wait_for(
                    self._score(feedback, answer, feedbacks),
                    timeout=self._timeout,
                )
            except asyncio.TimeoutError:
                assessment.status = AssessmentStatus.FAILURE.value
                assessment.error_message = "Assessment timed out"
                feedback.assessment_status = AssessmentStatus.FAILURE.value
                await session.commit()
                await log_event(
                    session,
                    action="assessment_failed",
                    user_id=owner_id,
                    details={"feedbackId": feedback_id, "reason": "timeout"},
                )
                await session.commit()
                return
            except Exception as exc:  # noqa: BLE001
                logger.exception("assessment_failed feedback=%s", feedback_id)
                assessment.status = AssessmentStatus.FAILURE.value
                assessment.error_message = str(exc)[:500]
                feedback.assessment_status = AssessmentStatus.FAILURE.value
                # Do not mutate user feedback fields (rating/tags/comment).
                await session.commit()
                await log_event(
                    session,
                    action="assessment_failed",
                    user_id=owner_id,
                    details={"feedbackId": feedback_id, "reason": "error"},
                )
                await session.commit()
                return

            assessment.status = AssessmentStatus.SUCCESS.value
            assessment.overall = result.overall
            assessment.relevance = result.relevance
            assessment.accuracy = result.accuracy
            assessment.completeness = result.completeness
            assessment.traceability = result.traceability
            assessment.actionability = result.actionability
            assessment.notes = result.notes
            assessment.error_message = None
            feedback.assessment_status = AssessmentStatus.SUCCESS.value
            await log_event(
                session,
                action="assessment_completed",
                user_id=owner_id,
                details={"feedbackId": feedback_id, "overall": result.overall},
            )
            await session.commit()

    async def _score(self, feedback, answer, feedbacks: FeedbackRepository):
        if self._force_fail:
            raise RuntimeError("Forced assessment failure")
        # Tiny await so timeouts can exercise the async path.
        await asyncio.sleep(0)
        return score_assessment(
            AssessmentInput(
                query=answer.query,
                answer_payload=parse_answer_payload(answer.response_json),
                rating=feedback.rating,
                tags=feedbacks.tags_list(feedback),
                comment=feedback.comment,
            )
        )


_default_worker = AssessmentWorker()


async def run_assessment_job(feedback_id: str, owner_id: str) -> None:
    await _default_worker.run(feedback_id, owner_id)
