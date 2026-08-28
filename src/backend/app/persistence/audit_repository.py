"""SQLite-backed audit recorder (`FR-AUTH-007`).

Replaces the T02 in-memory placeholder. Retention is 90 days (`CAS-CON-005`,
`docs/design/audit_log.html`).
"""

from __future__ import annotations

import uuid
from collections.abc import Iterable
from dataclasses import dataclass, replace
from datetime import UTC, datetime, timedelta

from app.domain.audit import AuditEvent, AuditEventType, AuditResult
from app.persistence.schema import ensure_schema
from app.persistence.sqlite import SqliteConnectionProvider

RETENTION = timedelta(days=90)


@dataclass(frozen=True, slots=True)
class AuditQuery:
    since: datetime | None = None
    event_type: AuditEventType | None = None
    actor_email: str | None = None
    result: AuditResult | None = None


@dataclass(frozen=True, slots=True)
class AuditSummary:
    total: int
    successful: int
    failed: int
    unique_actors: int


def _parse_timestamp(value: str) -> datetime:
    parsed = datetime.fromisoformat(value)
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=UTC)


class SqliteAuditRecorder:
    def __init__(self, connections: SqliteConnectionProvider) -> None:
        self._connections = connections

    def initialize(self) -> None:
        with self._connections.session() as connection:
            ensure_schema(connection)

    def record(self, event: AuditEvent) -> None:
        stored = event if event.id else replace(event, id=str(uuid.uuid4()))
        with self._connections.session() as connection:
            connection.execute(
                """
                INSERT INTO audit_events (
                    id, occurred_at, event_type, result, actor_email, actor_id, ip_address, detail
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    stored.id,
                    stored.occurred_at.isoformat(),
                    stored.event_type.value,
                    stored.result.value,
                    stored.actor_email,
                    stored.actor_id,
                    stored.ip_address,
                    stored.detail,
                ),
            )

    def recent(self) -> Iterable[AuditEvent]:
        return self.query(AuditQuery())

    def query(self, query: AuditQuery) -> tuple[AuditEvent, ...]:
        self._prune()
        clauses = ["occurred_at >= ?"]
        params: list[object] = [(query.since or (datetime.now(tz=UTC) - RETENTION)).isoformat()]
        if query.event_type is not None:
            clauses.append("event_type = ?")
            params.append(query.event_type.value)
        if query.actor_email:
            clauses.append("actor_email = ? COLLATE NOCASE")
            params.append(query.actor_email)
        if query.result is not None:
            clauses.append("result = ?")
            params.append(query.result.value)
        sql = (
            "SELECT id, occurred_at, event_type, result, actor_email, actor_id, ip_address, detail "
            f"FROM audit_events WHERE {' AND '.join(clauses)} ORDER BY occurred_at DESC"
        )
        with self._connections.session() as connection:
            rows = connection.execute(sql, params).fetchall()
        return tuple(
            AuditEvent(
                id=row["id"],
                occurred_at=_parse_timestamp(row["occurred_at"]),
                event_type=AuditEventType(row["event_type"]),
                result=AuditResult(row["result"]),
                actor_email=row["actor_email"],
                actor_id=row["actor_id"],
                ip_address=row["ip_address"],
                detail=row["detail"],
            )
            for row in rows
        )

    def summarize(self, query: AuditQuery) -> AuditSummary:
        events = self.query(query)
        actors = {event.actor_email for event in events if event.actor_email}
        successful = sum(1 for event in events if event.result is AuditResult.SUCCESS)
        return AuditSummary(
            total=len(events),
            successful=successful,
            failed=len(events) - successful,
            unique_actors=len(actors),
        )

    def _prune(self) -> None:
        cutoff = (datetime.now(tz=UTC) - RETENTION).isoformat()
        with self._connections.session() as connection:
            connection.execute("DELETE FROM audit_events WHERE occurred_at < ?", (cutoff,))
