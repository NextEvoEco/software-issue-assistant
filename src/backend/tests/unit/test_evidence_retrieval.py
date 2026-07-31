"""Evidence retrieval ownership and ranking contract tests."""

from __future__ import annotations

import pytest
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.core.security import hash_password
from app.models import Base, FileStage, FileType, Role, User
from app.repositories import FileRepository, SegmentRepository
from app.services.evidence_retrieval import EvidenceRetrievalService
from app.services.problem_determination import ProblemDetermination
from app.services.vector_indexer import InMemoryVectorIndexer, VectorRecord, set_vector_indexer


async def _seed_owner(session: AsyncSession, email: str) -> User:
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
        email=email,
        display_name=email.split("@")[0],
        password_hash=hash_password("Owner!Passw0rd1"),
        is_active=True,
    )
    user.roles.append(role)
    session.add(user)
    await session.flush()
    return user


@pytest.mark.asyncio
async def test_retrieval_returns_source_locator_confidence_similarity() -> None:
    engine = create_async_engine("sqlite+aiosqlite:///:memory:", future=True)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    factory = async_sessionmaker(bind=engine, expire_on_commit=False)

    async with factory() as session:
        owner = await _seed_owner(session, "alice@example.com")
        files = FileRepository(session)
        segments = SegmentRepository(session)
        record = await files.create(
            owner_id=owner.id,
            name="auth-bug.txt",
            mime="text/plain",
            size=100,
            file_type=FileType.TXT,
            storage_path="/tmp/auth-bug.txt",
        )
        await files.update_stage(record.id, owner.id, stage=FileStage.READY)
        segment = await segments.create(
            file_id=record.id,
            owner_id=owner.id,
            content="Login fails after upgrade to version 2.1 with HTTP 401",
            field_type="problem_description",
            page=1,
            line=2,
        )
        await session.commit()

        indexer = InMemoryVectorIndexer()
        await indexer.index_segments(
            [
                VectorRecord(
                    segment_id=segment.id,
                    file_id=record.id,
                    owner_id=owner.id,
                    content=segment.content,
                    field_type=segment.field_type,
                    processing_generation=1,
                )
            ]
        )
        set_vector_indexer(indexer)

        service = EvidenceRetrievalService(session)
        result = await service.retrieve(
            owner_id=owner.id,
            determination=ProblemDetermination(
                sufficient=True,
                filled_slots={
                    "problem_description": "login fails",
                    "observed_symptoms": "401",
                    "affected_version": "2.1",
                },
                missing_slots=(),
                query_text="Login fails version 2.1 HTTP 401",
            ),
        )

    assert result.no_results is False
    candidate = result.all_candidates[0]
    assert candidate.file_name == "auth-bug.txt"
    assert candidate.locator.page == 1
    assert candidate.locator.line == 2
    assert 0 < candidate.similarity <= 1
    assert 0 < candidate.confidence <= 1


@pytest.mark.asyncio
async def test_owner_isolation_and_not_ready_exclusion() -> None:
    engine = create_async_engine("sqlite+aiosqlite:///:memory:", future=True)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    factory = async_sessionmaker(bind=engine, expire_on_commit=False)

    async with factory() as session:
        alice = await _seed_owner(session, "alice2@example.com")
        bob = User(
            email="bob2@example.com",
            display_name="Bob",
            password_hash=hash_password("Bob!Passw0rd12"),
            is_active=True,
        )
        session.add(bob)
        await session.flush()

        files = FileRepository(session)
        segments = SegmentRepository(session)
        bob_file = await files.create(
            owner_id=bob.id,
            name="secret.txt",
            mime="text/plain",
            size=10,
            file_type=FileType.TXT,
            storage_path="/tmp/secret.txt",
        )
        await files.update_stage(bob_file.id, bob.id, stage=FileStage.READY)
        bob_segment = await segments.create(
            file_id=bob_file.id,
            owner_id=bob.id,
            content="Login fails version 2.1 HTTP 401",
            field_type="problem_description",
        )

        pending = await files.create(
            owner_id=alice.id,
            name="pending.txt",
            mime="text/plain",
            size=10,
            file_type=FileType.TXT,
            storage_path="/tmp/pending.txt",
        )
        pending_segment = await segments.create(
            file_id=pending.id,
            owner_id=alice.id,
            content="Login fails version 2.1 HTTP 401",
            field_type="problem_description",
        )
        await session.commit()

        indexer = InMemoryVectorIndexer()
        await indexer.index_segments(
            [
                VectorRecord(
                    segment_id=bob_segment.id,
                    file_id=bob_file.id,
                    owner_id=bob.id,
                    content=bob_segment.content,
                    field_type=bob_segment.field_type,
                    processing_generation=1,
                ),
                VectorRecord(
                    segment_id=pending_segment.id,
                    file_id=pending.id,
                    owner_id=alice.id,
                    content=pending_segment.content,
                    field_type=pending_segment.field_type,
                    processing_generation=1,
                ),
            ]
        )
        set_vector_indexer(indexer)

        service = EvidenceRetrievalService(session)
        result = await service.retrieve(
            owner_id=alice.id,
            determination=ProblemDetermination(
                sufficient=True,
                filled_slots={
                    "problem_description": "login",
                    "observed_symptoms": "401",
                    "affected_version": "2.1",
                },
                missing_slots=(),
                query_text="Login fails version 2.1 HTTP 401",
            ),
        )

    assert result.all_candidates == []
    assert result.no_results is True
