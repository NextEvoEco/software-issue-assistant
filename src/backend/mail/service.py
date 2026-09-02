from __future__ import annotations

import smtplib
from dataclasses import dataclass
from email.message import EmailMessage
from typing import Protocol

from app.persistence import SQLiteRepository
from audit import AuditService
from auth.authz import require_role
from auth.models import AuthenticatedUser
from mail.models import SmtpEncryption, SmtpSettings, SmtpSettingsView


SMTP_COLLECTION = "smtp_settings"
MAIL_FAILURE_COLLECTION = "mail_failures"
SMTP_RECORD_ID = "global"


class SmtpConnector(Protocol):
    def test(self, settings: SmtpSettings, recipient: str) -> None:
        pass

    def send(self, settings: SmtpSettings, message: EmailMessage) -> None:
        pass


@dataclass(frozen=True)
class MailDeliveryResult:
    delivered: bool
    error: str | None = None


class StandardSmtpConnector:
    def test(self, settings: SmtpSettings, recipient: str) -> None:
        message = EmailMessage()
        message["From"] = f"{settings.sender_display_name} <{settings.sender_email}>"
        message["To"] = recipient
        message["Subject"] = "Software Issue Assistant SMTP test"
        message.set_content("SMTP connection test.")
        self.send(settings, message)

    def send(self, settings: SmtpSettings, message: EmailMessage) -> None:
        if settings.encryption == SmtpEncryption.SSL_TLS:
            server = smtplib.SMTP_SSL(settings.host, settings.port, timeout=10)
        else:
            server = smtplib.SMTP(settings.host, settings.port, timeout=10)
        with server:
            if settings.encryption == SmtpEncryption.STARTTLS:
                server.starttls()
            if settings.username or settings.password:
                server.login(settings.username, settings.password)
            server.send_message(message)


class MailService:
    def __init__(
        self,
        repository: SQLiteRepository,
        connector: SmtpConnector | None = None,
        audit_service: AuditService | None = None,
    ) -> None:
        self.repository = repository
        self.connector = connector or StandardSmtpConnector()
        self.audit_service = audit_service

    def save_settings(self, requester: AuthenticatedUser, settings: SmtpSettings) -> SmtpSettingsView:
        require_role(requester, "admin")
        _validate_settings(settings)
        self.repository.upsert(SMTP_COLLECTION, SMTP_RECORD_ID, _encode_settings(settings))
        return mask_settings(settings)

    def get_settings(self, requester: AuthenticatedUser) -> SmtpSettingsView | None:
        require_role(requester, "admin")
        settings = self._load_settings()
        return mask_settings(settings) if settings else None

    def test_connection(self, requester: AuthenticatedUser, recipient: str) -> MailDeliveryResult:
        require_role(requester, "admin")
        settings = self._require_settings()
        try:
            self.connector.test(settings, recipient)
        except Exception as exc:  # noqa: BLE001 - adapter boundary normalizes provider failures.
            self._log_failure("smtp_test", str(exc), requester)
            return MailDeliveryResult(False, str(exc))
        return MailDeliveryResult(True)

    def send_notification(self, recipient: str, subject: str, body: str) -> MailDeliveryResult:
        settings = self._load_settings()
        if settings is None:
            self._log_failure("mail_send", "SMTP settings are not configured.", None)
            return MailDeliveryResult(False, "SMTP settings are not configured.")

        message = EmailMessage()
        message["From"] = f"{settings.sender_display_name} <{settings.sender_email}>"
        message["To"] = recipient
        message["Subject"] = subject
        message.set_content(body)
        try:
            self.connector.send(settings, message)
        except Exception as exc:  # noqa: BLE001 - mail failure must not block caller workflows.
            self._log_failure("mail_send", str(exc), None)
            return MailDeliveryResult(False, str(exc))
        return MailDeliveryResult(True)

    def list_failures(self) -> list[dict]:
        return [record.payload for record in self.repository.list(MAIL_FAILURE_COLLECTION)]

    def _require_settings(self) -> SmtpSettings:
        settings = self._load_settings()
        if settings is None:
            raise ValueError("SMTP settings are not configured.")
        return settings

    def _load_settings(self) -> SmtpSettings | None:
        record = self.repository.get(SMTP_COLLECTION, SMTP_RECORD_ID)
        if record is None:
            return None
        return _decode_settings(record.payload)

    def _log_failure(
        self,
        operation: str,
        error: str,
        requester: AuthenticatedUser | None,
    ) -> None:
        import uuid
        from datetime import UTC, datetime

        occurred_at = datetime.now(UTC).isoformat()
        self.repository.upsert(
            MAIL_FAILURE_COLLECTION,
            str(uuid.uuid4()),
            {"operation": operation, "error": error, "timestamp": occurred_at},
        )
        if self.audit_service is not None:
            self.audit_service.record_event(
                operation=operation,
                result="failure",
                ip_address="internal",
                user_id=requester.user_id if requester else None,
                user_email=requester.email if requester else None,
            )


def mask_settings(settings: SmtpSettings) -> SmtpSettingsView:
    return SmtpSettingsView(
        host=settings.host,
        port=settings.port,
        username=settings.username,
        password_configured=bool(settings.password),
        password_mask="********" if settings.password else None,
        encryption=settings.encryption.value,
        sender_display_name=settings.sender_display_name,
        sender_email=settings.sender_email,
    )


def _validate_settings(settings: SmtpSettings) -> None:
    if not settings.host.strip():
        raise ValueError("SMTP host is required.")
    if settings.port <= 0 or settings.port > 65535:
        raise ValueError("SMTP port is invalid.")
    if not settings.sender_email.strip():
        raise ValueError("Sender email is required.")


def _encode_settings(settings: SmtpSettings) -> dict:
    return {
        "host": settings.host,
        "port": settings.port,
        "username": settings.username,
        "password": settings.password,
        "encryption": settings.encryption.value,
        "sender_display_name": settings.sender_display_name,
        "sender_email": settings.sender_email,
    }


def _decode_settings(payload: dict) -> SmtpSettings:
    return SmtpSettings(
        host=payload["host"],
        port=payload["port"],
        username=payload["username"],
        password=payload["password"],
        encryption=SmtpEncryption(payload["encryption"]),
        sender_display_name=payload["sender_display_name"],
        sender_email=payload["sender_email"],
    )
