from __future__ import annotations

from datetime import UTC, datetime, timedelta
from uuid import uuid4

from app.persistence import SQLiteRepository
from audit.models import AuditEvent
from auth.authz import require_role
from auth.models import AuthenticatedUser


AUDIT_COLLECTION = "audit_events"
RETENTION_DAYS = 90


class AuditService:
    def __init__(self, repository: SQLiteRepository) -> None:
        self.repository = repository

    def record_event(
        self,
        *,
        operation: str,
        result: str,
        ip_address: str,
        user_id: str | None = None,
        user_email: str | None = None,
        timestamp: datetime | None = None,
    ) -> AuditEvent:
        occurred_at = timestamp or datetime.now(UTC)
        event = AuditEvent(
            event_id=str(uuid4()),
            timestamp=occurred_at.isoformat(),
            user_id=user_id,
            user_email=user_email.lower() if user_email else None,
            operation=operation,
            result=result,
            ip_address=ip_address,
            retention_expires_at=(occurred_at + timedelta(days=RETENTION_DAYS)).isoformat(),
        )
        self.repository.upsert(AUDIT_COLLECTION, event.event_id, event.__dict__)
        return event

    def list_events(self, requester: AuthenticatedUser) -> list[AuditEvent]:
        require_role(requester, "admin")
        return [
            AuditEvent(**record.payload)
            for record in sorted(
                self.repository.list(AUDIT_COLLECTION),
                key=lambda item: item.payload["timestamp"],
                reverse=True,
            )
        ]
