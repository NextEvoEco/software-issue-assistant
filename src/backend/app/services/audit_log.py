"""Admin-only audit log listing (`FR-AUTH-007`)."""

from __future__ import annotations

from app.domain.audit import AuditEvent
from app.persistence.audit_repository import AuditQuery, AuditSummary, SqliteAuditRecorder


class AuditLogService:
    def __init__(self, recorder: SqliteAuditRecorder) -> None:
        self._recorder = recorder

    def listing(self, query: AuditQuery) -> tuple[tuple[AuditEvent, ...], AuditSummary]:
        events = self._recorder.query(query)
        return events, self._recorder.summarize(query)
