"""Composition root for the API layer.

Wiring concrete adapters to service constructors happens here and only here, which is
what keeps services depending on protocols rather than provider clients.
"""

from __future__ import annotations

from datetime import timedelta
from functools import lru_cache

from app import __version__
from app.adapters.contracts import AiProvider, AuditRecorder, MailSender, VectorIndex
from app.adapters.file_storage import LocalFileStorageAdapter
from app.adapters.jwt_tokens import JwtSessionTokenCodec
from app.adapters.openai_provider import OpenAiProviderAdapter
from app.adapters.password_hasher import BcryptPasswordHasher
from app.adapters.smtp_mailer import SmtpMailerAdapter
from app.adapters.vector_index import ChromaVectorIndexAdapter
from app.core.config import Settings, get_settings
from app.persistence.audit_repository import SqliteAuditRecorder
from app.persistence.feedback_repository import SqliteFeedbackRepository
from app.persistence.file_repository import SqliteFileRepository
from app.persistence.preference_repository import SqlitePreferenceRepository
from app.persistence.smtp_settings_repository import SqliteSmtpSettingsRepository
from app.persistence.sqlite import SqliteConnectionProvider
from app.persistence.user_repository import SqliteUserRepository
from app.services.account_admin import AccountAdminService
from app.services.audit_log import AuditLogService
from app.services.auth_session import AuthSessionService
from app.services.consultation import ConsultationService
from app.services.feedback import FeedbackEnrichmentService
from app.services.file_lifecycle import FileLifecycleService
from app.services.foundation_health import FoundationHealthService
from app.services.personal_settings import PersonalSettingsService
from app.services.smtp_settings import SmtpSettingsService


def build_connections(settings: Settings) -> SqliteConnectionProvider:
    return SqliteConnectionProvider(settings)


def build_user_repository(
    settings: Settings,
    *,
    connections: SqliteConnectionProvider | None = None,
) -> SqliteUserRepository:
    repository = SqliteUserRepository(connections or build_connections(settings))
    repository.initialize()
    return repository


def build_audit_recorder(
    settings: Settings,
    *,
    connections: SqliteConnectionProvider | None = None,
) -> SqliteAuditRecorder:
    recorder = SqliteAuditRecorder(connections or build_connections(settings))
    recorder.initialize()
    return recorder


def build_smtp_store(
    settings: Settings,
    *,
    connections: SqliteConnectionProvider | None = None,
) -> SqliteSmtpSettingsRepository:
    store = SqliteSmtpSettingsRepository(connections or build_connections(settings))
    store.initialize()
    return store


def build_mail_sender(
    settings: Settings,
    *,
    store: SqliteSmtpSettingsRepository | None = None,
) -> SmtpMailerAdapter:
    adapter = SmtpMailerAdapter(settings)
    resolved_store = store or build_smtp_store(settings)
    credentials = resolved_store.credentials()
    if credentials is not None:
        adapter.use_credentials(credentials)
    return adapter


def build_foundation_health_service(settings: Settings) -> FoundationHealthService:
    return FoundationHealthService(
        application=settings.app_name,
        version=__version__,
        structured_storage=build_connections(settings),
        file_storage=LocalFileStorageAdapter(settings),
        vector_index=ChromaVectorIndexAdapter(settings),
        ai_provider=OpenAiProviderAdapter(settings),
        mail_sender=build_mail_sender(settings),
    )


def build_auth_session_service(
    settings: Settings,
    *,
    users: SqliteUserRepository | None = None,
    audit: AuditRecorder | None = None,
) -> AuthSessionService:
    connections = build_connections(settings)
    return AuthSessionService(
        users=users or build_user_repository(settings, connections=connections),
        password_hasher=BcryptPasswordHasher(),
        token_codec=JwtSessionTokenCodec(settings),
        audit=audit or build_audit_recorder(settings, connections=connections),
        max_failed_attempts=settings.max_failed_login_attempts,
        lock_duration=timedelta(minutes=settings.account_lock_minutes),
    )


def build_account_admin_service(
    settings: Settings,
    *,
    users: SqliteUserRepository | None = None,
    audit: AuditRecorder | None = None,
    mail: MailSender | None = None,
) -> AccountAdminService:
    connections = build_connections(settings)
    return AccountAdminService(
        users=users or build_user_repository(settings, connections=connections),
        password_hasher=BcryptPasswordHasher(),
        audit=audit or build_audit_recorder(settings, connections=connections),
        mail=mail
        or build_mail_sender(settings, store=build_smtp_store(settings, connections=connections)),
    )


def build_audit_log_service(
    settings: Settings,
    *,
    audit: SqliteAuditRecorder | None = None,
) -> AuditLogService:
    return AuditLogService(audit or build_audit_recorder(settings))


def build_preference_repository(
    settings: Settings,
    *,
    connections: SqliteConnectionProvider | None = None,
) -> SqlitePreferenceRepository:
    repository = SqlitePreferenceRepository(connections or build_connections(settings))
    repository.initialize()
    return repository


def build_personal_settings_service(
    settings: Settings,
    *,
    users: SqliteUserRepository | None = None,
    preferences: SqlitePreferenceRepository | None = None,
    files: LocalFileStorageAdapter | None = None,
) -> PersonalSettingsService:
    connections = build_connections(settings)
    return PersonalSettingsService(
        users=users or build_user_repository(settings, connections=connections),
        preferences=preferences
        or build_preference_repository(settings, connections=connections),
        files=files or LocalFileStorageAdapter(settings),
    )


def build_smtp_settings_service(
    settings: Settings,
    *,
    store: SqliteSmtpSettingsRepository | None = None,
    mail: MailSender | None = None,
    audit: AuditRecorder | None = None,
) -> SmtpSettingsService:
    connections = build_connections(settings)
    resolved_store = store or build_smtp_store(settings, connections=connections)
    return SmtpSettingsService(
        store=resolved_store,
        mail=mail or build_mail_sender(settings, store=resolved_store),
        audit=audit or build_audit_recorder(settings, connections=connections),
    )


def build_file_repository(
    settings: Settings,
    *,
    connections: SqliteConnectionProvider | None = None,
) -> SqliteFileRepository:
    repository = SqliteFileRepository(connections or build_connections(settings))
    repository.initialize()
    return repository


def build_file_lifecycle_service(
    settings: Settings,
    *,
    files: SqliteFileRepository | None = None,
    storage: LocalFileStorageAdapter | None = None,
    vectors: VectorIndex | None = None,
    audit: AuditRecorder | None = None,
) -> FileLifecycleService:
    connections = build_connections(settings)
    return FileLifecycleService(
        files=files or build_file_repository(settings, connections=connections),
        storage=storage or LocalFileStorageAdapter(settings),
        vectors=vectors or ChromaVectorIndexAdapter(settings),
        audit=audit or build_audit_recorder(settings, connections=connections),
    )


def build_consultation_service(
    settings: Settings,
    *,
    vectors: VectorIndex | None = None,
    ai: AiProvider | None = None,
    files: SqliteFileRepository | None = None,
) -> ConsultationService:
    connections = build_connections(settings)
    return ConsultationService(
        vectors=vectors or ChromaVectorIndexAdapter(settings),
        ai=ai or OpenAiProviderAdapter(settings),
        files=files or build_file_repository(settings, connections=connections),
    )


def build_feedback_repository(
    settings: Settings,
    *,
    connections: SqliteConnectionProvider | None = None,
) -> SqliteFeedbackRepository:
    repository = SqliteFeedbackRepository(connections or build_connections(settings))
    repository.initialize()
    return repository


def build_feedback_enrichment_service(
    settings: Settings,
    *,
    store: SqliteFeedbackRepository | None = None,
    ai: AiProvider | None = None,
    files: FileLifecycleService | None = None,
) -> FeedbackEnrichmentService:
    connections = build_connections(settings)
    return FeedbackEnrichmentService(
        store=store or build_feedback_repository(settings, connections=connections),
        ai=ai or OpenAiProviderAdapter(settings),
        files=files or build_file_lifecycle_service(settings),
    )


@lru_cache(maxsize=1)
def get_connections() -> SqliteConnectionProvider:
    return build_connections(get_settings())


@lru_cache(maxsize=1)
def get_user_repository() -> SqliteUserRepository:
    return build_user_repository(get_settings(), connections=get_connections())


@lru_cache(maxsize=1)
def get_audit_recorder() -> SqliteAuditRecorder:
    return build_audit_recorder(get_settings(), connections=get_connections())


@lru_cache(maxsize=1)
def get_smtp_store() -> SqliteSmtpSettingsRepository:
    return build_smtp_store(get_settings(), connections=get_connections())


@lru_cache(maxsize=1)
def get_mail_sender() -> SmtpMailerAdapter:
    return build_mail_sender(get_settings(), store=get_smtp_store())


@lru_cache(maxsize=1)
def get_foundation_health_service() -> FoundationHealthService:
    return build_foundation_health_service(get_settings())


@lru_cache(maxsize=1)
def get_auth_session_service() -> AuthSessionService:
    return build_auth_session_service(
        get_settings(), users=get_user_repository(), audit=get_audit_recorder()
    )


@lru_cache(maxsize=1)
def get_account_admin_service() -> AccountAdminService:
    return build_account_admin_service(
        get_settings(),
        users=get_user_repository(),
        audit=get_audit_recorder(),
        mail=get_mail_sender(),
    )


@lru_cache(maxsize=1)
def get_audit_log_service() -> AuditLogService:
    return build_audit_log_service(get_settings(), audit=get_audit_recorder())


@lru_cache(maxsize=1)
def get_preference_repository() -> SqlitePreferenceRepository:
    return build_preference_repository(get_settings(), connections=get_connections())


@lru_cache(maxsize=1)
def get_personal_settings_service() -> PersonalSettingsService:
    return build_personal_settings_service(
        get_settings(),
        users=get_user_repository(),
        preferences=get_preference_repository(),
    )


@lru_cache(maxsize=1)
def get_smtp_settings_service() -> SmtpSettingsService:
    return build_smtp_settings_service(
        get_settings(),
        store=get_smtp_store(),
        mail=get_mail_sender(),
        audit=get_audit_recorder(),
    )


@lru_cache(maxsize=1)
def get_file_repository() -> SqliteFileRepository:
    return build_file_repository(get_settings(), connections=get_connections())


@lru_cache(maxsize=1)
def get_file_lifecycle_service() -> FileLifecycleService:
    return build_file_lifecycle_service(
        get_settings(),
        files=get_file_repository(),
        audit=get_audit_recorder(),
    )


@lru_cache(maxsize=1)
def get_consultation_service() -> ConsultationService:
    return build_consultation_service(
        get_settings(),
        files=get_file_repository(),
    )


@lru_cache(maxsize=1)
def get_feedback_repository() -> SqliteFeedbackRepository:
    return build_feedback_repository(get_settings(), connections=get_connections())


@lru_cache(maxsize=1)
def get_feedback_enrichment_service() -> FeedbackEnrichmentService:
    return build_feedback_enrichment_service(
        get_settings(),
        store=get_feedback_repository(),
        files=get_file_lifecycle_service(),
    )
