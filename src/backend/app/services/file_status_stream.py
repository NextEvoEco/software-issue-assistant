"""SSE streaming for file processing status."""

from __future__ import annotations

import asyncio
import json
from typing import AsyncIterator

from app.models.file_enums import FileStage
from app.services.file_status_events import FileStatusEvent, latest_status, subscribe, unsubscribe


HEARTBEAT_SECONDS = 15
TERMINAL_STAGES = {FileStage.READY, FileStage.ERROR}


def event_payload(event: FileStatusEvent) -> dict[str, object]:
    payload: dict[str, object] = {
        "id": event.file_id,
        "stage": event.stage.value,
        "progress": event.progress,
        "parsedFields": event.parsed_fields,
    }
    if event.error:
        payload["error"] = event.error
    return payload


async def stream_file_status(file_id: str, owner_id: str) -> AsyncIterator[str]:
    queue = await subscribe(file_id, owner_id)
    try:
        while True:
            try:
                event = await asyncio.wait_for(queue.get(), timeout=HEARTBEAT_SECONDS)
            except asyncio.TimeoutError:
                yield ": heartbeat\n\n"
                continue

            yield f"data: {json.dumps(event_payload(event))}\n\n"
            if event.stage in TERMINAL_STAGES:
                break
    finally:
        unsubscribe(file_id, owner_id, queue)
