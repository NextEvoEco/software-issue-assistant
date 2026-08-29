"""SQLite-backed structured persistence boundary.

Feature schemas belong to T02-T07. T01 provides connection and session handling only
(``docs/specs/cas.md`` ``CAS-CON-002``, ``docs/specs/css.md`` ``PK-BE-004``).
"""

from app.persistence.audit_repository import SqliteAuditRecorder
from app.persistence.feedback_repository import SqliteFeedbackRepository
from app.persistence.file_repository import SqliteFileRepository
from app.persistence.preference_repository import SqlitePreferenceRepository
from app.persistence.schema import ensure_schema
from app.persistence.smtp_settings_repository import SqliteSmtpSettingsRepository
from app.persistence.sqlite import SqliteConnectionProvider
from app.persistence.user_repository import AccountCounts, SqliteUserRepository

__all__ = [
    "AccountCounts",
    "SqliteAuditRecorder",
    "SqliteConnectionProvider",
    "SqliteFeedbackRepository",
    "SqliteFileRepository",
    "SqlitePreferenceRepository",
    "SqliteSmtpSettingsRepository",
    "SqliteUserRepository",
    "ensure_schema",
]
