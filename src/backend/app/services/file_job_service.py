"""Background processing queue for uploaded files."""

from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable

ProcessHandler = Callable[[str, str], Awaitable[None]]

_handler: ProcessHandler | None = None
_enqueued: set[str] = set()


def register_process_handler(handler: ProcessHandler) -> None:
    global _handler
    _handler = handler


def enqueue_file_processing(file_id: str, owner_id: str) -> None:
    key = f"{owner_id}:{file_id}"
    if key in _enqueued:
        return
    _enqueued.add(key)

    async def _run() -> None:
        if _handler is None:
            return
        try:
            await _handler(file_id, owner_id)
        finally:
            _enqueued.discard(key)

    try:
        loop = asyncio.get_running_loop()
    except RuntimeError:
        return
    loop.create_task(_run())


def reset_queue_state_for_tests() -> None:
    _enqueued.clear()
