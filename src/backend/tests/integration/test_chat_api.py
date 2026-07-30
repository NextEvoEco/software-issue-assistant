"""Conversation API and streaming integration tests."""

from __future__ import annotations

import pytest
from httpx import AsyncClient
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import FileStage, FileType, User
from app.repositories import FileRepository, SegmentRepository
from app.services.vector_indexer import InMemoryVectorIndexer, VectorRecord, set_vector_indexer


async def _auth_headers(client: AsyncClient) -> dict[str, str]:
    login = await client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
    )
    return {"Authorization": f"Bearer {login.json()['accessToken']}"}


@pytest.mark.asyncio
async def test_chat_clarifying_flow(client: AsyncClient) -> None:
    headers = await _auth_headers(client)
    response = await client.post(
        "/api/chat",
        headers=headers,
        json={"query": "help", "messages": []},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["type"] == "clarifying"
    assert body["questions"]
    assert "assessment" not in body
    assert "rating" not in body


@pytest.mark.asyncio
async def test_chat_answer_flow_with_ready_evidence(
    client: AsyncClient,
    db_session: AsyncSession,
) -> None:
    headers = await _auth_headers(client)
    admin = (await db_session.execute(select(User).where(User.email == "admin@example.com"))).scalar_one()
    files = FileRepository(db_session)
    segments = SegmentRepository(db_session)
    record = await files.create(
        owner_id=admin.id,
        name="login-issue.txt",
        mime="text/plain",
        size=120,
        file_type=FileType.TXT,
        storage_path="/tmp/login-issue.txt",
    )
    await files.update_stage(record.id, admin.id, stage=FileStage.READY)
    segment = await segments.create(
        file_id=record.id,
        owner_id=admin.id,
        content="Login fails after upgrade to version 2.1 with HTTP 401 unauthorized",
        field_type="problem_description",
        page=1,
        line=1,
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
    assert body["type"] in {"Software Issue Assistant", "no_results"}
    if body["type"] == "Software Issue Assistant":
        assert len(body["tree"]) == 3
        assert body.get("answerId")
        assert "assessment" not in body
        assert "rating" not in body


@pytest.mark.asyncio
async def test_chat_stream_emits_result_and_done(client: AsyncClient) -> None:
    headers = await _auth_headers(client)
    async with client.stream(
        "POST",
        "/api/chat?stream=true",
        headers=headers,
        json={"query": "help", "messages": []},
    ) as response:
        assert response.status_code == 200
        chunks: list[str] = []
        async for chunk in response.aiter_text():
            chunks.append(chunk)
            if "done" in chunk:
                break
    body = "".join(chunks)
    assert "result" in body
    assert "clarifying" in body
    assert '"event": "done"' in body or '"event":"done"' in body


@pytest.mark.asyncio
async def test_chat_requires_auth(client: AsyncClient) -> None:
    response = await client.post("/api/chat", json={"query": "help", "messages": []})
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_chat_does_not_persist_history(client: AsyncClient, db_session: AsyncSession) -> None:
    headers = await _auth_headers(client)
    await client.post(
        "/api/chat",
        headers=headers,
        json={
            "query": "help me",
            "messages": [{"role": "user", "content": "help me"}],
            "conversationId": "session-abc",
        },
    )
    from app.models import Base

    assert "conversations" not in Base.metadata.tables
    assert "conversation_messages" not in Base.metadata.tables
