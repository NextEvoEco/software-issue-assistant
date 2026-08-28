"""SMTP settings and connectivity testing (`FR-AUTH-008`, `SDS-INT-004`)."""

from __future__ import annotations

from collections.abc import Callable
from datetime import UTC, datetime

from app.adapters.contracts import AuditRecorder, MailSender
from app.domain.audit import AuditEvent, AuditEventType, AuditResult
from app.domain.identity import IdentityContext
from app.domain.mail import MailDeliveryError, SmtpEncryption, SmtpSettings
from app.domain.results import Outcome, OutcomeStatus
from app.persistence.smtp_settings_repository import SqliteSmtpSettingsRepository

Clock = Callable[[], datetime]


def utc_now() -> datetime:
    return datetime.now(tz=UTC)


class SmtpSettingsService:
    def __init__(
        self,
        *,
        store: SqliteSmtpSettingsRepository,
        mail: MailSender,
        audit: AuditRecorder,
        clock: Clock = utc_now,
    ) -> None:
        self._store = store
        self._mail = mail
        self._audit = audit
        self._clock = clock

    def read(self) -> SmtpSettings | None:
        return self._store.public_settings()

    def save(
        self,
        *,
        actor: IdentityContext,
        host: str,
        port: int,
        username: str,
        password: str | None,
        encryption: SmtpEncryption,
        display_name: str,
        sender_email: str,
        ip_address: str | None,
    ) -> Outcome[SmtpSettings]:
        if not host.strip():
            return Outcome.failure(
                OutcomeStatus.VALIDATION_FAILURE,
                "host is required",
                {"host": "required"},
            )
        if port < 1 or port > 65535:
            return Outcome.failure(
                OutcomeStatus.VALIDATION_FAILURE,
                "port must be between 1 and 65535",
                {"port": "out_of_range"},
            )
        settings = self._store.save(
            host=host.strip(),
            port=port,
            username=username.strip(),
            password=password if password else None,
            encryption=encryption,
            display_name=display_name.strip(),
            sender_email=sender_email.strip(),
            keep_existing_password=not password,
        )
        credentials = self._store.credentials()
        if credentials is not None:
            self._mail.use_credentials(credentials)
        self._audit.record(
            AuditEvent(
                occurred_at=self._clock(),
                event_type=AuditEventType.SMTP_SETTINGS_SAVED,
                result=AuditResult.SUCCESS,
                actor_email=actor.email,
                actor_id=actor.user_id,
                ip_address=ip_address,
                detail=f"smtp settings saved for {settings.host}:{settings.port}",
            )
        )
        return Outcome.success(settings)

    def test(
        self,
        *,
        actor: IdentityContext,
        recipient: str | None,
        ip_address: str | None,
    ) -> Outcome[SmtpSettings]:
        credentials = self._store.credentials()
        if credentials is None or not credentials.host:
            return Outcome.failure(
                OutcomeStatus.MAIL_FAILURE,
                "SMTP host is not configured",
                {"smtp": "not_configured"},
            )
        self._mail.use_credentials(credentials)
        try:
            self._mail.test_connection(recipient=recipient)
        except MailDeliveryError as error:
            self._audit.record(
                AuditEvent(
                    occurred_at=self._clock(),
                    event_type=AuditEventType.SMTP_TESTED,
                    result=AuditResult.FAILURE,
                    actor_email=actor.email,
                    actor_id=actor.user_id,
                    ip_address=ip_address,
                    detail=error.message,
                )
            )
            return Outcome.failure(
                OutcomeStatus.MAIL_FAILURE, error.message, {"smtp": "test_failed"}
            )

        now = self._clock()
        self._store.mark_tested(now)
        self._audit.record(
            AuditEvent(
                occurred_at=now,
                event_type=AuditEventType.SMTP_TESTED,
                result=AuditResult.SUCCESS,
                actor_email=actor.email,
                actor_id=actor.user_id,
                ip_address=ip_address,
                detail="smtp connection test succeeded",
            )
        )
        settings = self._store.public_settings()
        assert settings is not None
        return Outcome.success(settings)
