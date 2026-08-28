"""Single-row SMTP settings store.

The password column is written and used for delivery; it is never copied onto the
public :class:`~app.domain.mail.SmtpSettings` view.
"""

from __future__ import annotations

from datetime import UTC, datetime

from app.domain.mail import SmtpCredentials, SmtpEncryption, SmtpSettings
from app.persistence.schema import ensure_schema
from app.persistence.sqlite import SqliteConnectionProvider


def _parse_timestamp(value: str | None) -> datetime | None:
    if value is None:
        return None
    parsed = datetime.fromisoformat(value)
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=UTC)


class SqliteSmtpSettingsRepository:
    def __init__(self, connections: SqliteConnectionProvider) -> None:
        self._connections = connections

    def initialize(self) -> None:
        with self._connections.session() as connection:
            ensure_schema(connection)

    def public_settings(self) -> SmtpSettings | None:
        credentials = self.credentials()
        if credentials is None:
            return None
        last_tested = self._last_tested_at()
        return SmtpSettings(
            host=credentials.host,
            port=credentials.port,
            username=credentials.username,
            encryption=credentials.encryption,
            display_name=credentials.display_name,
            sender_email=credentials.sender_email,
            password_configured=bool(credentials.password),
            last_tested_at=last_tested,
        )

    def credentials(self) -> SmtpCredentials | None:
        with self._connections.session() as connection:
            row = connection.execute(
                """
                SELECT host, port, username, password, encryption, display_name, sender_email
                  FROM smtp_settings WHERE id = 1
                """
            ).fetchone()
        if row is None:
            return None
        return SmtpCredentials(
            host=row["host"],
            port=int(row["port"]),
            username=row["username"],
            password=row["password"],
            encryption=SmtpEncryption(row["encryption"]),
            display_name=row["display_name"],
            sender_email=row["sender_email"],
        )

    def save(
        self,
        *,
        host: str,
        port: int,
        username: str,
        password: str | None,
        encryption: SmtpEncryption,
        display_name: str,
        sender_email: str,
        keep_existing_password: bool,
    ) -> SmtpSettings:
        existing = self.credentials()
        stored_password = existing.password if keep_existing_password and existing else password
        with self._connections.session() as connection:
            connection.execute(
                """
                INSERT INTO smtp_settings (
                    id, host, port, username, password, encryption, display_name, sender_email,
                    last_tested_at
                ) VALUES (1, ?, ?, ?, ?, ?, ?, ?, NULL)
                ON CONFLICT(id) DO UPDATE SET
                    host = excluded.host,
                    port = excluded.port,
                    username = excluded.username,
                    password = excluded.password,
                    encryption = excluded.encryption,
                    display_name = excluded.display_name,
                    sender_email = excluded.sender_email
                """,
                (
                    host,
                    port,
                    username,
                    stored_password,
                    encryption.value,
                    display_name,
                    sender_email,
                ),
            )
        settings = self.public_settings()
        assert settings is not None
        return settings

    def mark_tested(self, when: datetime) -> None:
        with self._connections.session() as connection:
            connection.execute(
                "UPDATE smtp_settings SET last_tested_at = ? WHERE id = 1",
                (when.isoformat(),),
            )

    def _last_tested_at(self) -> datetime | None:
        with self._connections.session() as connection:
            row = connection.execute(
                "SELECT last_tested_at FROM smtp_settings WHERE id = 1"
            ).fetchone()
        if row is None:
            return None
        return _parse_timestamp(row["last_tested_at"])
