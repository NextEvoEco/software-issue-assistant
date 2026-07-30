"""End-to-end Issue Trace conversation integration tests."""

from __future__ import annotations

import pytest
from httpx import AsyncClient
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Base, FileStage, FileType, User
from app.repositories import FileRepository, SegmentRepository
from app.services.vector_indexer import InMemoryVectorIndexer, VectorRecord, set_vector_indexer


async def _login(client: AsyncClient) -> dict[str, str]:
    response = await client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
    )
    return {"Authorization": f"Bearer {response.json()['accessToken']}"}


@pytest.mark.asyncio
async def test_incomplete_then_complete_conversation_flow(
    client: AsyncClient,
    db_session: AsyncSession,
) -> None:
    headers = await _login(client)
    admin = (await db_session.execute(select(User).where(User.email == "admin@example.com"))).scalar_one()

    files = FileRepository(db_session)
    segments = SegmentRepository(db_session)
    record = await files.create(
        owner_id=admin.id,
        name="trace-fixture.txt",
        mime="text/plain",
        size=200,
        file_type=FileType.TXT,
        storage_path="/tmp/trace-fixture.txt",
    )
    await files.update_stage(record.id, admin.id, stage=FileStage.READY)
    segment = await segments.create(
        file_id=record.id,
        owner_id=admin.id,
        content="Login fails after upgrade to version 2.1 with HTTP 401. Solution: clear browser cache.",
        field_type="solution",
        page=1,
        line=3,
    )
    await db_session.commit()

    indexer = InMemoryVectorIndexer()
    await indexer.index_segments(
        [
            VectorRecord(
                segment_id=segment.id,
                file_id=record.id,
                owner_id=admin.id,
                content=segment.content,
                field_type="solution",
                processing_generation=1,
            ),
            VectorRecord(
                segment_id=f"{segment.id}-problem",
                file_id=record.id,
                owner_id=admin.id,
                content="Login fails after upgrade to version 2.1 with HTTP 401",
                field_type="problem_description",
                processing_generation=1,
            ),
        ]
    )
    set_vector_indexer(indexer)

    first = await client.post("/api/chat", headers=headers, json={"query": "help", "messages": []})
    assert first.status_code == 200
    assert first.json()["type"] == "clarifying"

    second = await client.post(
        "/api/chat",
        headers=headers,
        json={
            "query": "Login fails after upgrade to version 2.1 with HTTP 401",
            "messages": [
                {"role": "user", "content": "help"},
                {"role": "assistant", "content": first.json()["questions"][0]},
                {
                    "role": "user",
                    "content": "Login fails after upgrade to version 2.1 with HTTP 401",
                },
            ],
            "conversationId": "local-session-1",
        },
    )
    assert second.status_code == 200
    body = second.json()
    assert body["type"] in {"Software Issue Assistant", "no_results"}
    if body["type"] == "Software Issue Assistant":
        assert body["tree"][0]["id"] == "RESOLUTION"
        assert any(
            entry["citation"]["fileName"] == "trace-fixture.txt"
            for section in body["tree"]
            for field in section["fields"]
            for entry in field["entries"]
        )
        assert "rating" not in body
        assert "assessment" not in body


@pytest.mark.asyncio
async def test_cross_user_evidence_not_returned(
    client: AsyncClient,
    db_session: AsyncSession,
) -> None:
    headers = await _login(client)
    other = User(
        email="other-chat@example.com",
        display_name="Other",
        password_hash=__import__("app.core.security", fromlist=["hash_password"]).hash_password(
            "Other!Passw0rd1"
        ),
        is_active=True,
    )
    db_session.add(other)
    await db_session.flush()
    files = FileRepository(db_session)
    segments = SegmentRepository(db_session)
    foreign = await files.create(
        owner_id=other.id,
        name="secret-trace.txt",
        mime="text/plain",
        size=50,
        file_type=FileType.TXT,
        storage_path="/tmp/secret-trace.txt",
    )
    await files.update_stage(foreign.id, other.id, stage=FileStage.READY)
    segment = await segments.create(
        file_id=foreign.id,
        owner_id=other.id,
        content="Login fails after upgrade to version 2.1 with HTTP 401",
        field_type="problem_description",
    )
    await db_session.commit()

    indexer = InMemoryVectorIndexer()
    await indexer.index_segments(
        [
            VectorRecord(
                segment_id=segment.id,
                file_id=foreign.id,
                owner_id=other.id,
                content=segment.content,
                field_type=segment.field_type,
                processing_generation=1,
            )
        ]
    )
    set_vector_indexer(indexer)

    response = await client.post(
        "/api/chat",
        headers=headers,
        json={
            "query": "Login fails after upgrade to version 2.1 with HTTP 401",
            "messages": [
                {
                    "role": "user",
                    "content": "Login fails after upgrade to version 2.1 with HTTP 401",
                }
            ],
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body["type"] == "no_results"


@pytest.mark.asyncio
async def test_stateless_history_after_request(client: AsyncClient) -> None:
    headers = await _login(client)
    await client.post(
        "/api/chat",
        headers=headers,
        json={
            "query": "help",
            "messages": [{"role": "user", "content": "help"}],
            "conversationId": "ephemeral",
        },
    )
    assert "conversations" not in Base.metadata.tables
    assert "conversation_messages" not in Base.metadata.tables
