"""Repositories for knowledge feedback domain."""

from __future__ import annotations

import json
from typing import Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.answer_feedback import AnswerFeedback
from app.models.ai_self_assessment import AiSelfAssessment
from app.models.conversation_answer import ConversationAnswer
from app.models.feedback_enums import AssessmentStatus
from app.models.structured_issue import StructuredIssue


class AnswerRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def create(
        self,
        *,
        owner_id: str,
        query: str,
        response_json: str,
        response_type: str,
        low_confidence: bool = False,
        conversation_id: str | None = None,
    ) -> ConversationAnswer:
        record = ConversationAnswer(
            owner_id=owner_id,
            query=query,
            response_json=response_json,
            response_type=response_type,
            low_confidence=low_confidence,
            conversation_id=conversation_id,
        )
        self._session.add(record)
        await self._session.flush()
        return record

    async def get_by_id(self, answer_id: str, owner_id: str) -> Optional[ConversationAnswer]:
        result = await self._session.execute(
            select(ConversationAnswer).where(
                ConversationAnswer.id == answer_id,
                ConversationAnswer.owner_id == owner_id,
            )
        )
        return result.scalar_one_or_none()


class FeedbackRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_answer(self, answer_id: str, owner_id: str) -> Optional[AnswerFeedback]:
        result = await self._session.execute(
            select(AnswerFeedback).where(
                AnswerFeedback.answer_id == answer_id,
                AnswerFeedback.owner_id == owner_id,
            )
        )
        return result.scalar_one_or_none()

    async def get_by_id(self, feedback_id: str, owner_id: str) -> Optional[AnswerFeedback]:
        result = await self._session.execute(
            select(AnswerFeedback).where(
                AnswerFeedback.id == feedback_id,
                AnswerFeedback.owner_id == owner_id,
            )
        )
        return result.scalar_one_or_none()

    async def get_by_idempotency(self, key: str) -> Optional[AnswerFeedback]:
        result = await self._session.execute(
            select(AnswerFeedback).where(AnswerFeedback.idempotency_key == key)
        )
        return result.scalar_one_or_none()

    async def create(
        self,
        *,
        owner_id: str,
        answer_id: str,
        rating: int,
        tags: list[str],
        comment: str | None,
        idempotency_key: str | None = None,
    ) -> AnswerFeedback:
        record = AnswerFeedback(
            owner_id=owner_id,
            answer_id=answer_id,
            rating=rating,
            tags_json=json.dumps(tags),
            comment=comment,
            assessment_status=AssessmentStatus.PENDING.value,
            idempotency_key=idempotency_key,
        )
        self._session.add(record)
        await self._session.flush()
        return record

    def tags_list(self, record: AnswerFeedback) -> list[str]:
        try:
            data = json.loads(record.tags_json or "[]")
        except json.JSONDecodeError:
            return []
        return [str(item) for item in data] if isinstance(data, list) else []


class AssessmentRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_feedback(self, feedback_id: str, owner_id: str) -> Optional[AiSelfAssessment]:
        result = await self._session.execute(
            select(AiSelfAssessment).where(
                AiSelfAssessment.feedback_id == feedback_id,
                AiSelfAssessment.owner_id == owner_id,
            )
        )
        return result.scalar_one_or_none()

    async def create_pending(self, *, feedback_id: str, owner_id: str) -> AiSelfAssessment:
        existing = await self.get_by_feedback(feedback_id, owner_id)
        if existing is not None:
            return existing
        record = AiSelfAssessment(
            feedback_id=feedback_id,
            owner_id=owner_id,
            status=AssessmentStatus.PENDING.value,
        )
        self._session.add(record)
        await self._session.flush()
        return record


class IssueRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_idempotency(self, owner_id: str, key: str) -> Optional[StructuredIssue]:
        result = await self._session.execute(
            select(StructuredIssue).where(
                StructuredIssue.owner_id == owner_id,
                StructuredIssue.idempotency_key == key,
            )
        )
        return result.scalar_one_or_none()

    async def get_by_public_id(self, public_id: str, owner_id: str) -> Optional[StructuredIssue]:
        result = await self._session.execute(
            select(StructuredIssue).where(
                StructuredIssue.public_id == public_id,
                StructuredIssue.owner_id == owner_id,
            )
        )
        return result.scalar_one_or_none()

    async def create(self, **kwargs) -> StructuredIssue:
        record = StructuredIssue(**kwargs)
        self._session.add(record)
        await self._session.flush()
        return record

    async def next_public_id(self) -> str:
        result = await self._session.execute(select(StructuredIssue.public_id))
        existing = {row[0] for row in result.all()}
        counter = 1
        while True:
            candidate = f"ISS-{counter:05d}"
            if candidate not in existing:
                return candidate
            counter += 1
