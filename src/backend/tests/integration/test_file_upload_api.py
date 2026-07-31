"""Integration tests for file upload API."""

from __future__ import annotations

import asyncio
import io
import zipfile

import pytest
from httpx import AsyncClient
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import UploadedFile
from app.services.file_job_service import enqueue_file_processing, register_process_handler, reset_queue_state_for_tests


@pytest.fixture(autouse=True)
def _reset_jobs() -> None:
    reset_queue_state_for_tests()


async def _auth_headers(client: AsyncClient) -> dict[str, str]:
    login = await client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
    )
    token = login.json()["accessToken"]
    return {"Authorization": f"Bearer {token}"}


def _docx_bytes() -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        archive.writestr("word/document.xml", "<w:document/>")
    return buffer.getvalue()


@pytest.mark.asyncio
async def test_upload_single_file_success(
    client: AsyncClient,
    db_session: AsyncSession,
    tmp_path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("UPLOAD_DIR", str(tmp_path))
    from app.core.config import get_settings

    get_settings.cache_clear()

    processed: list[tuple[str, str]] = []

    async def _handler(file_id: str, owner_id: str) -> None:
        processed.append((file_id, owner_id))

    register_process_handler(_handler)
    headers = await _auth_headers(client)

    response = await client.post(
        "/api/files",
        headers=headers,
        files=[("files", ("notes.txt", b"hello world", "text/plain"))],
    )
    assert response.status_code == 201
    body = response.json()
    assert len(body["uploads"]) == 1
    assert body["uploads"][0]["name"] == "notes.txt"
    assert body["uploads"][0]["size"] == 11

    await asyncio.sleep(0.05)
    assert len(processed) == 1

    record = (
        await db_session.execute(select(UploadedFile).where(UploadedFile.id == body["uploads"][0]["id"]))
    ).scalar_one()
    assert record.owner_id is not None
    assert record.upload_progress == 100


@pytest.mark.asyncio
async def test_upload_rejects_unsupported_format(client: AsyncClient) -> None:
    headers = await _auth_headers(client)
    response = await client.post(
        "/api/files",
        headers=headers,
        files=[("files", ("image.png", b"\x89PNG\r\n", "image/png"))],
    )
    assert response.status_code == 400
    assert "validation failed" in response.json()["detail"]["message"].lower()


@pytest.mark.asyncio
async def test_upload_requires_authentication(client: AsyncClient) -> None:
    response = await client.post(
        "/api/files",
        files=[("files", ("notes.txt", b"hello", "text/plain"))],
    )
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_upload_multiple_files(client: AsyncClient, tmp_path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("UPLOAD_DIR", str(tmp_path))
    from app.core.config import get_settings

    get_settings.cache_clear()
    headers = await _auth_headers(client)

    response = await client.post(
        "/api/files",
        headers=headers,
        files=[
            ("files", ("a.txt", b"alpha", "text/plain")),
            ("files", ("b.md", b"# beta", "text/markdown")),
            ("files", ("c.docx", _docx_bytes(), "application/vnd.openxmlformats-officedocument.wordprocessingml.document")),
        ],
    )
    assert response.status_code == 201
    assert len(response.json()["uploads"]) == 3


@pytest.mark.asyncio
async def test_enqueue_is_idempotent_per_file() -> None:
    calls: list[tuple[str, str]] = []

    async def _handler(file_id: str, owner_id: str) -> None:
        calls.append((file_id, owner_id))

    register_process_handler(_handler)
    enqueue_file_processing("file-1", "owner-1")
    enqueue_file_processing("file-1", "owner-1")
    await asyncio.sleep(0.05)
    assert len(calls) == 1
