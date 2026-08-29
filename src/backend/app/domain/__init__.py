"""Domain records, lifecycle states, and result envelopes.

This package depends on the standard library only. It must never import ``api``,
``services``, ``adapters``, ``persistence``, or any infrastructure client
(``docs/specs/cas.md`` ``CAS-ARCH-003``, ``docs/specs/css.md`` ``PK-BE-002``).
"""

from app.domain.audit import AuditEvent, AuditEventType, AuditResult
from app.domain.authorization import (
    AuthorizationDecision,
    DenialReason,
    OperationScope,
    authorize,
)
from app.domain.files import (
    DocumentType,
    EvidenceChunk,
    FieldCoverage,
    FileLifecycle,
    StoredFile,
)
from app.domain.health import ComponentHealth, FoundationHealth, HealthState
from app.domain.identity import (
    AccountLockState,
    AccountStatus,
    AuthenticatedSession,
    AuthFailure,
    IdentityContext,
    SessionToken,
    UserAccount,
    UserRole,
)
from app.domain.mail import MailDeliveryError, SmtpEncryption, SmtpSettings
from app.domain.results import Outcome, OutcomeStatus

__all__ = [
    "AccountLockState",
    "AccountStatus",
    "AuditEvent",
    "AuditEventType",
    "AuditResult",
    "AuthFailure",
    "AuthenticatedSession",
    "AuthorizationDecision",
    "ComponentHealth",
    "DenialReason",
    "DocumentType",
    "EvidenceChunk",
    "FieldCoverage",
    "FileLifecycle",
    "FoundationHealth",
    "HealthState",
    "IdentityContext",
    "MailDeliveryError",
    "OperationScope",
    "Outcome",
    "OutcomeStatus",
    "SessionToken",
    "SmtpEncryption",
    "SmtpSettings",
    "StoredFile",
    "UserAccount",
    "UserRole",
    "authorize",
]
