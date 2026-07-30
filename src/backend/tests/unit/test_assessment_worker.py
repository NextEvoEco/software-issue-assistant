"""Deterministic assessment scoring and worker tests."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.core.security import hash_password
from app.models import AssessmentStatus, Base, Role, User
from app.repositories.feedback_repository import (
    AnswerRepository,
    AssessmentRepository,
    FeedbackRepository,
)
from app.services.assessment_scorer import AssessmentInput, score_assessment
from app.services.assessment_worker import AssessmentWorker
from sqlalchemy import select

FIXTURE = Path(__file__).resolve().parents[1] / "data" / "assessment_fixture_incomplete.json"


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
        email="assess@example.com",
        display_name="Assess",
        password_hash=hash_password("Assess!Passw0rd1"),
        is_active=True,
    )
    user.roles.append(role)
    session.add(user)
    await session.flush()
    return user


def test_score_assessment_matches_fixture() -> None:
    raw = json.loads(FIXTURE.read_text(encoding="utf-8"))
    result = score_assessment(
        AssessmentInput(
            query=raw["query"],
            answer_payload=raw["answer"],
            rating=raw["rating"],
            tags=raw["tags"],
            comment=raw["comment"],
        )
    )
    expected = raw["expected"]
    assert result.overall == expected["overall"]
    assert result.relevance == expected["relevance"]
    assert result.accuracy == expected["accuracy"]
    assert result.completeness == expected["completeness"]
    assert result.traceability == expected["traceability"]
    assert result.actionability == expected["actionability"]
    assert "rating" in result.notes.lower()
    assert "incomplete" in result.notes


@pytest.mark.asyncio
async def test_assessment_worker_success_and_idempotent() -> None:
    engine = create_async_engine("sqlite+aiosqlite:///:memory:", future=True)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    factory = async_sessionmaker(bind=engine, expire_on_commit=False)

    async with factory() as session:
        owner = await _seed(session)
        answers = AnswerRepository(session)
        feedbacks = FeedbackRepository(session)
        assessments = AssessmentRepository(session)
        raw = json.loads(FIXTURE.read_text(encoding="utf-8"))
        answer = await answers.create(
            owner_id=owner.id,
            query=raw["query"],
            response_json=json.dumps(raw["answer"]),
            response_type="Software Issue Assistant",
        )
        feedback = await feedbacks.create(
            owner_id=owner.id,
            answer_id=answer.id,
            rating=raw["rating"],
            tags=raw["tags"],
            comment=raw["comment"],
        )
        await assessments.create_pending(feedback_id=feedback.id, owner_id=owner.id)
        await session.commit()
        feedback_id = feedback.id
        owner_id = owner.id
        rating_before = feedback.rating
        tags_before = feedback.tags_json

    worker = AssessmentWorker(session_factory=factory)
    await worker.run(feedback_id, owner_id)
    await worker.run(feedback_id, owner_id)

    async with factory() as session:
        assessment = await AssessmentRepository(session).get_by_feedback(feedback_id, owner_id)
        feedback = await FeedbackRepository(session).get_by_id(feedback_id, owner_id)
        assert assessment is not None and feedback is not None
        assert assessment.status == AssessmentStatus.SUCCESS.value
        assert feedback.assessment_status == AssessmentStatus.SUCCESS.value
        assert assessment.overall == raw["expected"]["overall"]
        assert assessment.attempt_count == 1
        assert feedback.rating == rating_before
        assert feedback.tags_json == tags_before


@pytest.mark.asyncio
async def test_assessment_worker_timeout_and_failure_preserve_feedback() -> None:
    engine = create_async_engine("sqlite+aiosqlite:///:memory:", future=True)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    factory = async_sessionmaker(bind=engine, expire_on_commit=False)

    async with factory() as session:
        owner = await _seed(session)
        answers = AnswerRepository(session)
        feedbacks = FeedbackRepository(session)
        assessments = AssessmentRepository(session)
        answer = await answers.create(
            owner_id=owner.id,
            query="q",
            response_json="{}",
            response_type="Software Issue Assistant",
        )
        feedback = await feedbacks.create(
            owner_id=owner.id,
            answer_id=answer.id,
            rating=5,
            tags=["other"],
            comment="keep me",
        )
        await assessments.create_pending(feedback_id=feedback.id, owner_id=owner.id)
        await session.commit()
        feedback_id = feedback.id
        owner_id = owner.id

    timeout_worker = AssessmentWorker(session_factory=factory, timeout_seconds=0.0)
    # Force an awaitable that never completes before timeout by monkeypatching _score.
    async def _hang(*_args, **_kwargs):
        import asyncio

        await asyncio.sleep(10)

    timeout_worker._score = _hang  # type: ignore[method-assign]
    await timeout_worker.run(feedback_id, owner_id)

    async with factory() as session:
        assessment = await AssessmentRepository(session).get_by_feedback(feedback_id, owner_id)
        feedback = await FeedbackRepository(session).get_by_id(feedback_id, owner_id)
        assert assessment is not None and feedback is not None
        assert assessment.status == AssessmentStatus.FAILURE.value
        assert "timed out" in (assessment.error_message or "").lower()
        assert feedback.comment == "keep me"
        assert feedback.rating == 5

    fail_worker = AssessmentWorker(session_factory=factory, force_fail=True)
    await fail_worker.run(feedback_id, owner_id)

    async with factory() as session:
        assessment = await AssessmentRepository(session).get_by_feedback(feedback_id, owner_id)
        feedback = await FeedbackRepository(session).get_by_id(feedback_id, owner_id)
        assert assessment is not None and feedback is not None
        assert assessment.status == AssessmentStatus.FAILURE.value
        assert feedback.comment == "keep me"
        assert assessment.attempt_count == 2
