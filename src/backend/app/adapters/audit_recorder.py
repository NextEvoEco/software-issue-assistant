"""In-memory audit recorder.

T02 needs somewhere to emit login and failed-login events; T03 owns durable audit
storage and the admin-only log screen (`FR-AUTH-007`). Replacing this class with a
SQLite-backed recorder in `app/api/dependencies.py` is the whole of that swap — no
calling code changes.
"""

from __future__ import annotations

from collections import deque
from collections.abc import Iterable

from app.domain.audit import AuditEvent

DEFAULT_CAPACITY = 500


class InMemoryAuditRecorder:
    def __init__(self, capacity: int = DEFAULT_CAPACITY) -> None:
        self._events: deque[AuditEvent] = deque(maxlen=capacity)

    def record(self, event: AuditEvent) -> None:
        self._events.append(event)

    def recent(self) -> Iterable[AuditEvent]:
        return tuple(self._events)
