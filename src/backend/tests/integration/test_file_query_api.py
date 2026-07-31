"""Integration tests for file query APIs."""

from __future__ import annotations

from pathlib import Path

import pytest
from httpx import AsyncClient
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from app.core.security import hash_password
from app.models import FileType, User
from app.repositories import FileRepository
from app.services.file_processing_pipeline import FileProcessingPipeline
from app.services.vector_indexer import InMemoryVectorIndexer, set_vector_indexer

DATA_DIR = Path(__file__).resolve().parents[4] / "tests" / "data"


async def _auth_headers(client: AsyncClient) -> dict[str, str]:
    login = await client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
    )
    return {"Authorization": f"Bearer {login.json()['accessToken']}"}


@pytest.mark.asyncio
async def test_list_files_and_segments_after_processing(
    client: AsyncClient,
    db_session: AsyncSession,
) -> None:
    headers = await _auth_headers(client)
    admin = (await db_session.execute(select(User).where(User.email == "admin@example.com"))).scalar_one()

    files = FileRepository(db_session)
    record = await files.create(
        owner_id=admin.id,
        name="listed.txt",
        mime="text/plain",
        size=10,
        file_type=FileType.TXT,
        storage_path=str(DATA_DIR / "sample.txt"),
    )
    await db_session.commit()

    session_factory = async_sessionmaker(bind=db_session.bind, expire_on_commit=False)
    set_vector_indexer(InMemoryVectorIndexer())
    pipeline = FileProcessingPipeline(session_factory=session_factory)
    await pipeline.process(record.id, admin.id)

    list_response = await client.get("/api/files", headers=headers)
    assert list_response.status_code == 200
    body = list_response.json()
    assert body["total"] >= 1
    assert body["limit"] == 10

    segments_response = await client.get(f"/api/files/{record.id}/segments", headers=headers)
    assert segments_response.status_code == 200
    assert len(segments_response.json()["segments"]) >= 1


@pytest.mark.asyncio
async def test_foreign_file_returns_404(client: AsyncClient, db_session: AsyncSession) -> None:
    headers = await _auth_headers(client)
    other = User(
        email="other@example.com",
        display_name="Other",
        password_hash=hash_password("Other!Passw0rd1"),
        is_active=True,
    )
    db_session.add(other)
    await db_session.flush()
    files = FileRepository(db_session)
    foreign = await files.create(
        owner_id=other.id,
        name="secret.txt",
        mime="text/plain",
        size=1,
        file_type=FileType.TXT,
        storage_path=str(DATA_DIR / "sample.txt"),
    )
    await db_session.commit()

    response = await client.get(f"/api/files/{foreign.id}/status", headers=headers)
    assert response.status_code == 404
