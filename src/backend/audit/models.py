from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AuditEvent:
    event_id: str
    timestamp: str
    user_id: str | None
    user_email: str | None
    operation: str
    result: str
    ip_address: str
    retention_expires_at: str
