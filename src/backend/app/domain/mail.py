"""SMTP configuration and delivery records.

Credentials never live on the public :class:`SmtpSettings` view (`NFR-SEC-002`).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum


class SmtpEncryption(StrEnum):
    STARTTLS = "starttls"
    SSL = "ssl"
    NONE = "none"


@dataclass(frozen=True, slots=True)
class SmtpSettings:
    """What an admin is allowed to read back after saving."""

    host: str
    port: int
    username: str
    encryption: SmtpEncryption
    display_name: str
    sender_email: str
    password_configured: bool
    last_tested_at: datetime | None = None


@dataclass(frozen=True, slots=True)
class SmtpCredentials:
    """Internal delivery settings. The password field must not leave the adapter."""

    host: str
    port: int
    username: str
    password: str | None
    encryption: SmtpEncryption
    display_name: str
    sender_email: str


class MailDeliveryError(Exception):
    """Raised when SMTP configuration or delivery fails."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message
