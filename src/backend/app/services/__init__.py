"""Application service boundaries.

Services orchestrate domain records and adapter protocols. Auth, settings, file
lifecycle, consultation, feedback, audit, and retention services belong to T02-T07;
T01 provides only the foundation health service that proves the layering executes
end to end.
"""

from app.services.account_admin import AccountAdminService, AccountChange, AccountList
from app.services.audit_log import AuditLogService
from app.services.auth_session import AuthSessionService, LoginRequest
from app.services.consultation import ConsultationService
from app.services.feedback import FeedbackEnrichmentService
from app.services.file_lifecycle import FileDetail, FileLifecycleService, FileList
from app.services.foundation_health import FoundationHealthService
from app.services.personal_settings import PersonalSettingsService
from app.services.smtp_settings import SmtpSettingsService

__all__ = [
    "AccountAdminService",
    "AccountChange",
    "AccountList",
    "AuditLogService",
    "AuthSessionService",
    "ConsultationService",
    "FeedbackEnrichmentService",
    "FileDetail",
    "FileLifecycleService",
    "FileList",
    "FoundationHealthService",
    "LoginRequest",
    "PersonalSettingsService",
    "SmtpSettingsService",
]
