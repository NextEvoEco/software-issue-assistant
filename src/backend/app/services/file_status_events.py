"""In-memory status events for file processing (consumed by SSE in t04)."""

from __future__ import annotations

import asyncio
from dataclasses import dataclass, field
from typing import Any

from app.models.file_enums import FileStage


@dataclass
class FileStatusEvent:
    file_id: str
    owner_id: str
    stage: FileStage
    progress: int = 0
    parsed_fields: list[str] = field(default_factory=list)
    error: str | None = None


_subscribers: dict[str, list[asyncio.Queue[FileStatusEvent]]] = {}
_latest: dict[str, FileStatusEvent] = {}


def _key(file_id: str, owner_id: str) -> str:
    return f"{owner_id}:{file_id}"


async def publish_status(event: FileStatusEvent) -> None:
    key = _key(event.file_id, event.owner_id)
    _latest[key] = event
    for queue in _subscribers.get(key, []):
        await queue.put(event)


async def subscribe(file_id: str, owner_id: str) -> asyncio.Queue[FileStatusEvent]:
    queue: asyncio.Queue[FileStatusEvent] = asyncio.Queue()
    key = _key(file_id, owner_id)
    _subscribers.setdefault(key, []).append(queue)
    latest = _latest.get(key)
    if latest is not None:
        await queue.put(latest)
    return queue


def unsubscribe(file_id: str, owner_id: str, queue: asyncio.Queue[FileStatusEvent]) -> None:
    key = _key(file_id, owner_id)
    listeners = _subscribers.get(key, [])
    if queue in listeners:
        listeners.remove(queue)
    if not listeners:
        _subscribers.pop(key, None)


def latest_status(file_id: str, owner_id: str) -> FileStatusEvent | None:
    return _latest.get(_key(file_id, owner_id))


def reset_status_events_for_tests() -> None:
    _subscribers.clear()
    _latest.clear()
