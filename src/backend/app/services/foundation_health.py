"""Foundation health service.

Exists so that ``api -> service -> domain -> persistence/adapter`` is a real executed
path in T01 rather than an assertion in a document. It calls each infrastructure
boundary through its protocol and returns a domain record.
"""

from __future__ import annotations

from app.adapters.contracts import AiProvider, FileStorage, MailSender, VectorIndex
from app.domain.health import ComponentHealth, FoundationHealth
from app.domain.results import Outcome
from app.persistence.sqlite import SqliteConnectionProvider


class FoundationHealthService:
    def __init__(
        self,
        *,
        application: str,
        version: str,
        structured_storage: SqliteConnectionProvider,
        file_storage: FileStorage,
        vector_index: VectorIndex,
        ai_provider: AiProvider,
        mail_sender: MailSender,
    ) -> None:
        self._application = application
        self._version = version
        self._structured_storage = structured_storage
        self._file_storage = file_storage
        self._vector_index = vector_index
        self._ai_provider = ai_provider
        self._mail_sender = mail_sender

    def inspect(self) -> Outcome[FoundationHealth]:
        components: tuple[ComponentHealth, ...] = (
            self._structured_storage.check_health(),
            self._file_storage.check_health(),
            self._vector_index.check_health(),
            self._ai_provider.check_health(),
            self._mail_sender.check_health(),
        )
        return Outcome.success(
            FoundationHealth(
                application=self._application,
                version=self._version,
                components=components,
            )
        )
