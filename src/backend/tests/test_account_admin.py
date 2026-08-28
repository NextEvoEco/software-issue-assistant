"""STS-TC-INT-002 / STS-TC-INT-001 (account-change audit) — admin accounts and SMTP."""

from __future__ import annotations

from app.adapters.password_hasher import BcryptPasswordHasher
from app.api.dependencies import build_user_repository
from app.core.config import Settings
from app.domain.audit import AuditEventType, AuditResult
from app.domain.identity import AccountStatus, IdentityContext, UserAccount, UserRole
from app.domain.mail import SmtpEncryption
from app.domain.results import OutcomeStatus
from app.persistence.audit_repository import AuditQuery, SqliteAuditRecorder
from app.persistence.smtp_settings_repository import SqliteSmtpSettingsRepository
from app.persistence.sqlite import SqliteConnectionProvider
from app.services.account_admin import AccountAdminService
from app.services.smtp_settings import SmtpSettingsService

from .conftest import FakeMailSender


def _actor(account: UserAccount) -> IdentityContext:
    return IdentityContext(
        user_id=account.id,
        email=account.email,
        display_name=account.display_name,
        role=account.role,
    )


def _admin_service(
    settings: Settings, audit: SqliteAuditRecorder, mail: FakeMailSender
) -> AccountAdminService:
    return AccountAdminService(
        users=build_user_repository(settings),
        password_hasher=BcryptPasswordHasher(rounds=4),
        audit=audit,
        mail=mail,
    )


def test_create_lists_and_filters_accounts(
    settings: Settings,
    admin_account: UserAccount,
    user_account: UserAccount,
    audit: SqliteAuditRecorder,
) -> None:
    mail = FakeMailSender(configured=True)
    service = _admin_service(settings, audit, mail)
    created = service.create_account(
        actor=_actor(admin_account),
        email="new.user@example.com",
        password="a-strong-secret",
        role=UserRole.USER,
        ip_address="10.0.0.8",
    )
    assert created.succeeded
    assert created.value is not None
    assert created.value.mail_delivered is True
    assert mail.sent[0]["to"] == "new.user@example.com"

    listing = service.list_accounts(email="new.user")
    assert listing.counts.total == 3
    assert listing.accounts[0].email == "new.user@example.com"
    users_only = service.list_accounts(role=UserRole.USER)
    assert {account.email for account in users_only.accounts} == {
        "viewer.lee@example.com",
        "new.user@example.com",
    }

    events = audit.query(AuditQuery(event_type=AuditEventType.ACCOUNT_CREATED))
    assert events[0].actor_email == admin_account.email
    assert events[0].ip_address == "10.0.0.8"
    assert "a-strong-secret" not in (events[0].detail or "")


def test_mail_failure_is_recorded_and_does_not_roll_back_create(
    settings: Settings, admin_account: UserAccount, audit: SqliteAuditRecorder
) -> None:
    mail = FakeMailSender(configured=True, fail=True)
    service = _admin_service(settings, audit, mail)
    outcome = service.create_account(
        actor=_actor(admin_account),
        email="notified@example.com",
        password="a-strong-secret",
        role=UserRole.USER,
        ip_address="10.0.0.9",
    )
    assert outcome.succeeded
    assert outcome.value is not None
    assert outcome.value.mail_delivered is False
    assert service.list_accounts(email="notified@example.com").accounts
    failures = audit.query(AuditQuery(event_type=AuditEventType.MAIL_FAILED))
    assert failures[0].result is AuditResult.FAILURE


def test_role_and_status_changes_are_audited(
    settings: Settings,
    admin_account: UserAccount,
    user_account: UserAccount,
    audit: SqliteAuditRecorder,
) -> None:
    service = _admin_service(settings, audit, FakeMailSender(configured=True))
    role = service.change_role(
        actor=_actor(admin_account),
        account_id=user_account.id,
        role=UserRole.ADMIN,
        ip_address="1.1.1.1",
    )
    assert role.succeeded
    deactivated = service.set_status(
        actor=_actor(admin_account),
        account_id=user_account.id,
        status=AccountStatus.INACTIVE,
        ip_address="1.1.1.1",
    )
    assert deactivated.succeeded
    types = {event.event_type for event in audit.recent()}
    assert AuditEventType.ROLE_CHANGED in types
    assert AuditEventType.ACCOUNT_STATUS_CHANGED in types


def test_smtp_settings_round_trip_hides_password(
    settings: Settings, audit: SqliteAuditRecorder
) -> None:
    store = SqliteSmtpSettingsRepository(SqliteConnectionProvider(settings))
    store.initialize()
    mail = FakeMailSender(configured=False)
    service = SmtpSettingsService(store=store, mail=mail, audit=audit)
    actor = IdentityContext(
        user_id="admin-1",
        email="wei.chen@example.com",
        display_name="Wei Chen",
        role=UserRole.ADMIN,
    )
    saved = service.save(
        actor=actor,
        host="smtp.example.com",
        port=587,
        username="noreply@example.com",
        password="super-secret",
        encryption=SmtpEncryption.STARTTLS,
        display_name="SIA",
        sender_email="noreply@example.com",
        ip_address="127.0.0.1",
    )
    assert saved.succeeded
    assert saved.value is not None
    assert saved.value.password_configured is True
    public = service.read()
    assert public is not None
    assert public.host == "smtp.example.com"
    credentials = store.credentials()
    assert credentials is not None
    assert credentials.password == "super-secret"

    tested = service.test(actor=actor, recipient="admin@example.com", ip_address="127.0.0.1")
    assert tested.succeeded
    assert mail.tested_with == "admin@example.com"

    failing = SmtpSettingsService(
        store=store, mail=FakeMailSender(configured=True, fail=True), audit=audit
    )
    failure = failing.test(actor=actor, recipient="admin@example.com", ip_address="127.0.0.1")
    assert failure.status is OutcomeStatus.MAIL_FAILURE
    assert service.read() is not None
