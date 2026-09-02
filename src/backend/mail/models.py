from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class SmtpEncryption(StrEnum):
    NONE = "none"
    STARTTLS = "starttls"
    SSL_TLS = "ssl_tls"


@dataclass(frozen=True)
class SmtpSettings:
    host: str
    port: int
    username: str
    password: str
    encryption: SmtpEncryption
    sender_display_name: str
    sender_email: str


@dataclass(frozen=True)
class SmtpSettingsView:
    host: str
    port: int
    username: str
    password_configured: bool
    password_mask: str | None
    encryption: str
    sender_display_name: str
    sender_email: str
