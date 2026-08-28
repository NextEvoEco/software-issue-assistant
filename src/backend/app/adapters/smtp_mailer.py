"""User-configured SMTP adapter (`CAS-INT-003`).

Configuration, connectivity test, and delivery live here. Feature services never import
``smtplib``. Failures become :class:`~app.domain.mail.MailDeliveryError`.
"""

from __future__ import annotations

import smtplib
from email.message import EmailMessage

from app.core.config import Settings
from app.domain.health import ComponentHealth, HealthState
from app.domain.mail import MailDeliveryError, SmtpCredentials, SmtpEncryption

COMPONENT_NAME = "mail_sender"


class SmtpMailerAdapter:
    """Keeps SMTP credentials and provider details out of every feature module."""

    def __init__(self, settings: Settings) -> None:
        self._env = settings
        self._override: SmtpCredentials | None = None

    def use_credentials(self, credentials: SmtpCredentials) -> None:
        self._override = credentials

    @property
    def configured(self) -> bool:
        credentials = self._credentials()
        return bool(credentials and credentials.host)

    def send(self, *, to: str, subject: str, body: str) -> None:
        credentials = self._require_credentials()
        message = EmailMessage()
        sender = credentials.sender_email or credentials.username or "noreply@localhost"
        if credentials.display_name:
            message["From"] = f"{credentials.display_name} <{sender}>"
        else:
            message["From"] = sender
        message["To"] = to
        message["Subject"] = subject
        message.set_content(body)
        try:
            connection = self._open(credentials)
            try:
                connection.send_message(message)
            finally:
                connection.quit()
        except (OSError, smtplib.SMTPException) as error:
            raise MailDeliveryError(str(error)) from error

    def test_connection(self, *, recipient: str | None = None) -> None:
        credentials = self._require_credentials()
        try:
            connection = self._open(credentials, timeout=10.0)
            connection.noop()
            connection.quit()
        except (OSError, smtplib.SMTPException) as error:
            raise MailDeliveryError(str(error)) from error
        if recipient:
            self.send(
                to=recipient,
                subject="Software Issue Assistant SMTP test",
                body="This is a connection test from Software Issue Assistant.",
            )

    def open_connection(self, timeout: float = 10.0) -> smtplib.SMTP:
        return self._open(self._require_credentials(), timeout=timeout)

    def check_health(self) -> ComponentHealth:
        credentials = self._credentials()
        if not credentials or not credentials.host:
            return ComponentHealth(
                COMPONENT_NAME,
                HealthState.NOT_CONFIGURED,
                "SMTP host is not set",
            )
        return ComponentHealth(
            COMPONENT_NAME, HealthState.READY, f"{credentials.host}:{credentials.port}"
        )

    def _require_credentials(self) -> SmtpCredentials:
        credentials = self._credentials()
        if credentials is None or not credentials.host:
            raise MailDeliveryError("SMTP host is not configured")
        return credentials

    def _credentials(self) -> SmtpCredentials | None:
        if self._override is not None:
            return self._override
        if not self._env.smtp_host:
            return None
        encryption = SmtpEncryption.STARTTLS if self._env.smtp_use_tls else SmtpEncryption.NONE
        return SmtpCredentials(
            host=self._env.smtp_host,
            port=self._env.smtp_port,
            username=self._env.smtp_username or "",
            password=self._env.smtp_password,
            encryption=encryption,
            display_name=self._env.app_name,
            sender_email=self._env.smtp_username or "",
        )

    @staticmethod
    def _open(credentials: SmtpCredentials, timeout: float = 10.0) -> smtplib.SMTP:
        if credentials.encryption is SmtpEncryption.SSL:
            connection: smtplib.SMTP = smtplib.SMTP_SSL(
                credentials.host, credentials.port, timeout=timeout
            )
        else:
            connection = smtplib.SMTP(credentials.host, credentials.port, timeout=timeout)
            if credentials.encryption is SmtpEncryption.STARTTLS:
                connection.starttls()
        if credentials.username and credentials.password:
            connection.login(credentials.username, credentials.password)
        return connection
