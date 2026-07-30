"""Background assessment job enqueue."""

from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable

AssessmentHandler = Callable[[str, str], Awaitable[None]]

_handler: AssessmentHandler | None = None
_enqueued: set[str] = set()


def register_assessment_handler(handler: AssessmentHandler) -> None:
    global _handler
    _handler = handler


def enqueue_assessment(feedback_id: str, owner_id: str) -> bool:
    """Enqueue once. Returns False if enqueue skipped due to missing handler/loop."""
    key = f"{owner_id}:{feedback_id}"
    if key in _enqueued:
        return True
    _enqueued.add(key)

    async def _run() -> None:
        try:
            if _handler is not None:
                await _handler(feedback_id, owner_id)
        finally:
            _enqueued.discard(key)

    try:
        loop = asyncio.get_running_loop()
    except RuntimeError:
        _enqueued.discard(key)
        return False
    loop.create_task(_run())
    return True


def reset_assessment_queue_for_tests() -> None:
    _enqueued.clear()
