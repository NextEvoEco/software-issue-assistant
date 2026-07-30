"""Persistence and ownership tests for knowledge feedback domain."""

from __future__ import annotations

import json

import pytest
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.core.security import hash_password
from app.models import (
    AssessmentStatus,
    Base,
    ConversationAnswer,
    Role,
    User,
)
from app.repositories.feedback_repository import (
    AnswerRepository,
    AssessmentRepository,
    FeedbackRepository,
    IssueRepository,
)
from sqlalchemy import select


async def _seed(session: AsyncSession) -> User:
    session.add_all(
        [
            Role(name="admin", description="Administrator"),
            Role(name="user", description="Standard user"),
            Role(name="viewer", description="Read-only viewer"),
        ]
    )
    await session.flush()
    role = (await session.execute(select(Role).where(Role.name == "user"))).scalar_one()
    user = User(
        email="feedback@example.com",
        display_name="Feedback",
        password_hash=hash_password("Feedback!Pass1"),
        is_active=True,
    )
    user.roles.append(role)
    session.add(user)
    await session.flush()
    return user


@pytest.mark.asyncio
async def test_feedback_assessment_issue_persist_with_owner_isolation() -> None:
    engine = create_async_engine("sqlite+aiosqlite:///:memory:", future=True)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    factory = async_sessionmaker(bind=engine, expire_on_commit=False)

    async with factory() as session:
        owner = await _seed(session)
        other = User(
            email="other-fb@example.com",
            display_name="Other",
            password_hash=hash_password("Other!Passw0rd1"),
            is_active=True,
        )
        session.add(other)
        await session.flush()

        answers = AnswerRepository(session)
        feedbacks = FeedbackRepository(session)
        assessments = AssessmentRepository(session)
        issues = IssueRepository(session)

        answer = await answers.create(
            owner_id=owner.id,
            query="Login fails version 2.1 HTTP 401",
            response_json=json.dumps({"type": "Software Issue Assistant", "tree": []}),
            response_type="Software Issue Assistant",
        )
        feedback = await feedbacks.create(
            owner_id=owner.id,
            answer_id=answer.id,
            rating=8,
            tags=["incomplete"],
            comment="Needs more evidence",
            idempotency_key="fb-1",
        )
        assessment = await assessments.create_pending(feedback_id=feedback.id, owner_id=owner.id)
        public_id = await issues.next_public_id()
        issue = await issues.create(
            public_id=public_id,
            owner_id=owner.id,
            answer_id=answer.id,
            title="Login fails after upgrade",
            issue_type="bug",
            severity="high",
            status="open",
            source_json=json.dumps({"fileName": "auth.txt"}),
            fields_json=json.dumps({"solution": "Clear cache"}),
            evidence_json=json.dumps([{"fileId": "f1", "segmentId": "s1"}]),
            query_snapshot=answer.query,
            answer_snapshot=answer.response_json,
            idempotency_key="iss-1",
        )
        await session.commit()

        assert await answers.get_by_id(answer.id, other.id) is None
        assert await feedbacks.get_by_answer(answer.id, other.id) is None
        assert await assessments.get_by_feedback(feedback.id, other.id) is None
        assert await issues.get_by_public_id(issue.public_id, other.id) is None
        assert assessment.status == AssessmentStatus.PENDING.value
        assert issue.public_id.startswith("ISS-")


@pytest.mark.asyncio
async def test_feedback_unique_per_owner_answer() -> None:
    engine = create_async_engine("sqlite+aiosqlite:///:memory:", future=True)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    factory = async_sessionmaker(bind=engine, expire_on_commit=False)

    async with factory() as session:
        owner = await _seed(session)
        answers = AnswerRepository(session)
        feedbacks = FeedbackRepository(session)
        answer = await answers.create(
            owner_id=owner.id,
            query="q",
            response_json="{}",
            response_type="Software Issue Assistant",
        )
        await feedbacks.create(
            owner_id=owner.id,
            answer_id=answer.id,
            rating=7,
            tags=[],
            comment=None,
        )
        await session.flush()
        with pytest.raises(IntegrityError):
            await feedbacks.create(
                owner_id=owner.id,
                answer_id=answer.id,
                rating=5,
                tags=[],
                comment=None,
            )
            await session.flush()
