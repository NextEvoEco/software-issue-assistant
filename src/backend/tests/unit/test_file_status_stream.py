"""Unit tests for SSE status stream."""

from __future__ import annotations

import asyncio

import pytest

from app.models.file_enums import FileStage
from app.services.file_status_events import FileStatusEvent, publish_status, reset_status_events_for_tests
from app.services.file_status_stream import stream_file_status


@pytest.fixture(autouse=True)
def _reset_events() -> None:
    reset_status_events_for_tests()


@pytest.mark.asyncio
async def test_stream_replays_latest_and_closes_on_terminal() -> None:
    await publish_status(
        FileStatusEvent(
            file_id="file-1",
            owner_id="owner-1",
            stage=FileStage.PARSING,
            progress=50,
        )
    )

    async def _collect() -> list[str]:
        chunks: list[str] = []
        async for chunk in stream_file_status("file-1", "owner-1"):
            chunks.append(chunk)
        return chunks

    task = asyncio.create_task(_collect())
    await asyncio.sleep(0.05)
    await publish_status(
        FileStatusEvent(
            file_id="file-1",
            owner_id="owner-1",
            stage=FileStage.READY,
            progress=100,
            parsed_fields=["problem_description"],
        )
    )
    chunks = await asyncio.wait_for(task, timeout=2)
    body = "".join(chunks)
    assert "parsing" in body
    assert "ready" in body
    assert "parsedFields" in body
