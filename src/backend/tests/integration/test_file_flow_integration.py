"""End-to-end file upload and list integration test."""

from __future__ import annotations

import io
from pathlib import Path

import pytest
from httpx import AsyncClient
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from app.models import FileStage, User
from app.services.file_processing_pipeline import FileProcessingPipeline
from app.services.vector_indexer import InMemoryVectorIndexer, set_vector_indexer

DATA_DIR = Path(__file__).resolve().parents[4] / "tests" / "data"


async def _login(client: AsyncClient) -> dict[str, str]:
    response = await client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
    )
    token = response.json()["accessToken"]
    return {"Authorization": f"Bearer {token}"}


@pytest.mark.asyncio
async def test_upload_to_ready_appears_in_list(client: AsyncClient, db_session: AsyncSession, tmp_path, monkeypatch):
    monkeypatch.setenv("UPLOAD_DIR", str(tmp_path))
    from app.core.config import get_settings

    get_settings.cache_clear()
    set_vector_indexer(InMemoryVectorIndexer())
    headers = await _login(client)

    files = {"files": ("flow.txt", io.BytesIO(DATA_DIR.joinpath("sample.txt").read_bytes()), "text/plain")}
    upload = await client.post("/api/files", headers=headers, files=files)
    assert upload.status_code == 201
    file_id = upload.json()["uploads"][0]["id"]

    admin = (await db_session.execute(select(User).where(User.email == "admin@example.com"))).scalar_one()
    session_factory = async_sessionmaker(bind=db_session.bind, expire_on_commit=False)
    pipeline = FileProcessingPipeline(session_factory=session_factory)
    await pipeline.process(file_id, admin.id)

    listed = await client.get("/api/files", headers=headers)
    assert listed.status_code == 200
    rows = listed.json()["files"]
    match = next(item for item in rows if item["id"] == file_id)
    assert match["stage"] == FileStage.READY.value
    assert match["parsedFields"]
