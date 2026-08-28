"""External adapter boundaries.

Only this package and ``app.persistence`` may import an infrastructure client
(``chromadb``, ``openai``, ``smtplib``, ``sqlite3``). Feature code depends on the
protocols in :mod:`app.adapters.contracts` instead (``docs/specs/cas.md``
``CAS-INT-002``, ``CAS-INT-003``, ``CAS-INT-004``; ``docs/specs/css.md`` ``PK-BE-004``).
"""

from app.adapters.audit_recorder import InMemoryAuditRecorder
from app.adapters.contracts import (
    AiProvider,
    AuditRecorder,
    FileStorage,
    MailSender,
    PasswordHasher,
    SessionTokenCodec,
    VectorIndex,
)
from app.adapters.file_storage import LocalFileStorageAdapter
from app.adapters.jwt_tokens import JwtSessionTokenCodec, SessionTokenError
from app.adapters.openai_provider import OpenAiProviderAdapter
from app.adapters.password_hasher import BcryptPasswordHasher
from app.adapters.smtp_mailer import SmtpMailerAdapter
from app.adapters.vector_index import ChromaVectorIndexAdapter

__all__ = [
    "AiProvider",
    "AuditRecorder",
    "BcryptPasswordHasher",
    "ChromaVectorIndexAdapter",
    "FileStorage",
    "InMemoryAuditRecorder",
    "JwtSessionTokenCodec",
    "LocalFileStorageAdapter",
    "MailSender",
    "OpenAiProviderAdapter",
    "PasswordHasher",
    "SessionTokenCodec",
    "SessionTokenError",
    "SmtpMailerAdapter",
    "VectorIndex",
]
