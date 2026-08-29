"""Audit event vocabulary.

T02 emits login and failed-login events; T03 adds account and role change events and
owns the storage and the admin-only audit log UI (`FR-AUTH-007`). Both tasks share this
one definition rather than each declaring their own, per the T02 task note.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum


class AuditEventType(StrEnum):
    LOGIN_SUCCEEDED = "login_succeeded"
    LOGIN_FAILED = "login_failed"
    LOGOUT = "logout"
    ACCOUNT_LOCKED = "account_locked"
    ACCOUNT_CREATED = "account_created"
    ACCOUNT_STATUS_CHANGED = "account_status_changed"
    ROLE_CHANGED = "role_changed"
    PASSWORD_RESET = "password_reset"
    MAIL_FAILED = "mail_failed"
    SMTP_SETTINGS_SAVED = "smtp_settings_saved"
    SMTP_TESTED = "smtp_tested"
    FILE_DELETED = "file_deleted"
    FILE_RECOVERED = "file_recovered"
    FILE_PURGED = "file_purged"


class AuditResult(StrEnum):
    SUCCESS = "success"
    FAILURE = "failure"


@dataclass(frozen=True, slots=True)
class AuditEvent:
    """`FR-AUTH-007` requires timestamp, user, operation type, result, and IP address."""

    occurred_at: datetime
    event_type: AuditEventType
    result: AuditResult
    actor_email: str | None
    actor_id: str | None
    ip_address: str | None
    detail: str | None = None
    id: str | None = None
