"""Protocols every infrastructure adapter implements.

Services depend on these shapes, never on a provider-specific client, so an adapter can
be replaced or doubled in tests without touching domain or service code.
"""

from __future__ import annotations

from collections.abc import Iterable
from datetime import datetime
from typing import Protocol, runtime_checkable

from app.domain.audit import AuditEvent
from app.domain.consultation import Clarification, ScoredChunk
from app.domain.feedback import SelfEvaluation
from app.domain.files import EvidenceChunk
from app.domain.health import ComponentHealth
from app.domain.identity import IdentityContext, SessionToken
from app.domain.mail import SmtpCredentials


@runtime_checkable
class HealthReporting(Protocol):
    """Every adapter can report whether its boundary is reachable."""

    def check_health(self) -> ComponentHealth: ...


@runtime_checkable
class FileStorage(HealthReporting, Protocol):
    """Local file content boundary. No feature module touches the filesystem directly."""

    def write(self, key: str, content: bytes) -> str: ...

    def read(self, key: str) -> bytes: ...

    def exists(self, key: str) -> bool: ...

    def delete(self, key: str) -> None: ...


@runtime_checkable
class VectorIndex(HealthReporting, Protocol):
    """Vector retrieval boundary backed by ChromaDB."""

    def connect(self) -> None: ...

    def collection_names(self) -> tuple[str, ...]: ...

    def upsert_chunks(self, chunks: Iterable[EvidenceChunk]) -> None: ...

    def delete_by_file(self, file_id: str) -> None: ...

    def query(self, text: str, *, limit: int = 8) -> tuple[ScoredChunk, ...]: ...


@runtime_checkable
class AiProvider(HealthReporting, Protocol):
    """LLM and embedding boundary.

    T01 exposes configuration and reachability only; extraction, clarification, answer
    generation, and self-evaluation belong to T05-T07.
    """

    @property
    def configured(self) -> bool: ...

    def suggest_clarification(
        self, question: str, history: tuple[str, ...]
    ) -> Clarification | None: ...

    def evaluate_answer(
        self,
        *,
        query: str,
        answer_summary: str,
        field_ids: tuple[str, ...],
    ) -> SelfEvaluation | None: ...


@runtime_checkable
class MailSender(HealthReporting, Protocol):
    """User-configured SMTP boundary (`CAS-INT-003`).

    Feature modules request delivery outcomes; they never see a provider client or a
    password.
    """

    @property
    def configured(self) -> bool: ...

    def send(self, *, to: str, subject: str, body: str) -> None: ...

    def test_connection(self, *, recipient: str | None = None) -> None: ...

    def use_credentials(self, credentials: SmtpCredentials) -> None: ...


@runtime_checkable
class PasswordHasher(Protocol):
    """Secret-aware boundary for credential hashing (`CAS-MOD-004`, `NFR-SEC-002`).

    Plaintext enters here and never leaves. No other module may hold a hashing library.
    """

    def hash(self, plaintext: str) -> str: ...

    def verify(self, plaintext: str, password_hash: str) -> bool: ...


@runtime_checkable
class SessionTokenCodec(Protocol):
    """JWT issue/verify boundary (`FR-AUTH-003`).

    There is no server-side session store: the token is the session.
    """

    def issue(self, identity: IdentityContext, *, now: datetime) -> SessionToken: ...

    def decode(self, token: str, *, now: datetime) -> IdentityContext: ...


@runtime_checkable
class AuditRecorder(Protocol):
    """Audit capture boundary.

    T02 emits login events through ``record``; T03 queries the same store for the
    admin-only log UI.
    """

    def record(self, event: AuditEvent) -> None: ...

    def recent(self) -> Iterable[AuditEvent]: ...
