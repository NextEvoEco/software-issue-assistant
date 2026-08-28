"""STS-TC-UNIT-001 - identity and session outcome specification.

Every credential and account-state combination must produce a distinguishable outcome,
and no path may expose a plaintext password.
"""

from __future__ import annotations

from datetime import UTC, datetime, timedelta

import pytest

from app.adapters.audit_recorder import InMemoryAuditRecorder
from app.adapters.jwt_tokens import JwtSessionTokenCodec, SessionTokenError
from app.adapters.password_hasher import BcryptPasswordHasher
from app.core.config import Settings
from app.domain.audit import AuditEventType, AuditResult
from app.domain.identity import (
    AccountStatus,
    AuthenticatedSession,
    AuthFailure,
    IdentityContext,
    UserRole,
)
from app.domain.results import Outcome, OutcomeStatus
from app.services.auth_session import AuthSessionService, LoginRequest

from .conftest import ADMIN_PASSWORD

START = datetime(2026, 8, 14, 14, 0, tzinfo=UTC)


class MovableClock:
    def __init__(self, start: datetime) -> None:
        self.now = start

    def __call__(self) -> datetime:
        return self.now

    def advance(self, delta: timedelta) -> None:
        self.now += delta


@pytest.fixture
def clock() -> MovableClock:
    return MovableClock(START)


@pytest.fixture
def audit() -> InMemoryAuditRecorder:
    return InMemoryAuditRecorder()


@pytest.fixture
def service(
    settings: Settings,
    audit: InMemoryAuditRecorder,
    clock: MovableClock,
) -> AuthSessionService:
    from app.api.dependencies import build_user_repository

    return AuthSessionService(
        users=build_user_repository(settings),
        password_hasher=BcryptPasswordHasher(rounds=4),
        token_codec=JwtSessionTokenCodec(settings),
        audit=audit,
        max_failed_attempts=settings.max_failed_login_attempts,
        lock_duration=timedelta(minutes=settings.account_lock_minutes),
        clock=clock,
    )


@pytest.fixture
def active_admin(service: AuthSessionService) -> None:
    service.provision_account(
        email="wei.chen@example.com",
        password=ADMIN_PASSWORD,
        display_name="Wei Chen",
        role=UserRole.ADMIN,
    )


def login(
    service: AuthSessionService, password: str, email: str = "wei.chen@example.com"
) -> Outcome[AuthenticatedSession]:
    return service.authenticate_user(LoginRequest(email=email, password=password))


@pytest.mark.usefixtures("active_admin")
def test_valid_credentials_on_an_active_account_produce_a_session(
    service: AuthSessionService,
) -> None:
    outcome = login(service, ADMIN_PASSWORD)

    assert outcome.succeeded
    assert outcome.value is not None
    assert outcome.value.identity.email == "wei.chen@example.com"
    assert outcome.value.identity.role is UserRole.ADMIN
    assert outcome.value.token.expires_at > START


@pytest.mark.usefixtures("active_admin")
def test_invalid_password_is_distinguishable_and_does_not_echo_the_input(
    service: AuthSessionService,
) -> None:
    outcome = login(service, "wrong-password")

    assert outcome.status is OutcomeStatus.AUTHENTICATION_FAILURE
    assert outcome.details["reason"] == AuthFailure.INVALID_CREDENTIALS.value
    assert "wrong-password" not in str(outcome)


def test_unknown_email_reports_the_same_reason_as_a_wrong_password(
    service: AuthSessionService,
) -> None:
    outcome = login(service, "anything", email="nobody@example.com")

    assert outcome.details["reason"] == AuthFailure.INVALID_CREDENTIALS.value


def test_inactive_account_cannot_sign_in(service: AuthSessionService) -> None:
    service.provision_account(
        email="dormant@example.com",
        password=ADMIN_PASSWORD,
        display_name="Dormant",
        role=UserRole.USER,
        status=AccountStatus.INACTIVE,
    )

    outcome = login(service, ADMIN_PASSWORD, email="dormant@example.com")

    assert outcome.details["reason"] == AuthFailure.ACCOUNT_INACTIVE.value


@pytest.mark.usefixtures("active_admin")
def test_repeated_failures_lock_the_account_and_report_the_lock_state(
    service: AuthSessionService,
    settings: Settings,
) -> None:
    for _ in range(settings.max_failed_login_attempts - 1):
        assert login(service, "wrong").details["reason"] == AuthFailure.INVALID_CREDENTIALS.value

    locking = login(service, "wrong")

    assert locking.details["reason"] == AuthFailure.ACCOUNT_LOCKED.value
    assert locking.details["failed_attempts"] == str(settings.max_failed_login_attempts)
    assert locking.details["locked_at"] == START.isoformat()
    expected_unlock = START + timedelta(minutes=settings.account_lock_minutes)
    assert locking.details["unlocks_at"] == expected_unlock.isoformat()


@pytest.mark.usefixtures("active_admin")
def test_a_locked_account_rejects_even_the_correct_password(
    service: AuthSessionService,
    settings: Settings,
) -> None:
    for _ in range(settings.max_failed_login_attempts):
        login(service, "wrong")

    outcome = login(service, ADMIN_PASSWORD)

    assert outcome.details["reason"] == AuthFailure.ACCOUNT_LOCKED.value


@pytest.mark.usefixtures("active_admin")
def test_the_lock_releases_itself_once_it_expires(
    service: AuthSessionService,
    settings: Settings,
    clock: MovableClock,
) -> None:
    for _ in range(settings.max_failed_login_attempts):
        login(service, "wrong")

    clock.advance(timedelta(minutes=settings.account_lock_minutes + 1))
    outcome = login(service, ADMIN_PASSWORD)

    assert outcome.succeeded


@pytest.mark.usefixtures("active_admin")
def test_a_successful_login_clears_the_failure_counter(
    service: AuthSessionService,
) -> None:
    login(service, "wrong")
    login(service, "wrong")
    assert login(service, ADMIN_PASSWORD).succeeded

    # If the counter had survived, three more failures would lock a 5-attempt account.
    for _ in range(3):
        assert login(service, "wrong").details["reason"] == AuthFailure.INVALID_CREDENTIALS.value


@pytest.mark.usefixtures("active_admin")
def test_a_valid_token_resolves_to_the_signed_in_identity(
    service: AuthSessionService,
) -> None:
    session = login(service, ADMIN_PASSWORD).value
    assert session is not None

    resolved = service.resolve_session(session.token.value)

    assert resolved.succeeded
    assert resolved.value == session.identity


@pytest.mark.usefixtures("active_admin")
def test_an_expired_token_is_reported_as_expired_not_merely_invalid(
    service: AuthSessionService,
    settings: Settings,
    clock: MovableClock,
) -> None:
    session = login(service, ADMIN_PASSWORD).value
    assert session is not None

    clock.advance(timedelta(minutes=settings.session_ttl_minutes + 1))
    resolved = service.resolve_session(session.token.value)

    assert resolved.details["reason"] == AuthFailure.SESSION_EXPIRED.value


def test_a_forged_token_is_rejected(service: AuthSessionService, settings: Settings) -> None:
    forged = JwtSessionTokenCodec(
        Settings(
            data_dir=settings.data_dir,
            session_secret="a-different-secret-that-is-also-long-enough",
        )
    ).issue(
        IdentityContext(user_id="x", email="x@example.com", display_name="X", role=UserRole.ADMIN),
        now=START,
    )

    resolved = service.resolve_session(forged.value)

    assert resolved.details["reason"] == AuthFailure.SESSION_INVALID.value


@pytest.mark.usefixtures("active_admin")
def test_deactivating_an_account_invalidates_its_live_token(
    service: AuthSessionService,
    settings: Settings,
) -> None:
    from dataclasses import replace

    from app.api.dependencies import build_user_repository

    session = login(service, ADMIN_PASSWORD).value
    assert session is not None

    users = build_user_repository(settings)
    account = users.find_by_email("wei.chen@example.com")
    assert account is not None
    users.save_login_state(replace(account, status=AccountStatus.INACTIVE))

    resolved = service.resolve_session(session.token.value)

    assert resolved.details["reason"] == AuthFailure.ACCOUNT_INACTIVE.value


@pytest.mark.usefixtures("active_admin")
def test_login_outcomes_emit_audit_events_for_t03_to_persist(
    service: AuthSessionService,
    audit: InMemoryAuditRecorder,
) -> None:
    login(service, "wrong")
    login(service, ADMIN_PASSWORD)

    events = list(audit.recent())
    types = [event.event_type for event in events]

    assert AuditEventType.LOGIN_FAILED in types
    assert AuditEventType.LOGIN_SUCCEEDED in types
    failed = next(e for e in events if e.event_type is AuditEventType.LOGIN_FAILED)
    assert failed.result is AuditResult.FAILURE
    assert failed.actor_email == "wei.chen@example.com"
    assert failed.occurred_at == START


@pytest.mark.usefixtures("active_admin")
def test_logout_is_audited(service: AuthSessionService, audit: InMemoryAuditRecorder) -> None:
    session = login(service, ADMIN_PASSWORD).value
    assert session is not None

    service.end_session(session.identity)

    assert any(event.event_type is AuditEventType.LOGOUT for event in audit.recent())


def test_no_stored_account_holds_the_plaintext_password(
    service: AuthSessionService,
    settings: Settings,
) -> None:
    from app.api.dependencies import build_user_repository

    service.provision_account(
        email="hashed@example.com",
        password=ADMIN_PASSWORD,
        display_name="Hashed",
        role=UserRole.USER,
    )

    account = build_user_repository(settings).find_by_email("hashed@example.com")

    assert account is not None
    assert ADMIN_PASSWORD not in account.password_hash
    assert account.password_hash.startswith("$2")


def test_password_hashes_are_salted_so_equal_passwords_differ() -> None:
    hasher = BcryptPasswordHasher(rounds=4)

    first = hasher.hash(ADMIN_PASSWORD)
    second = hasher.hash(ADMIN_PASSWORD)

    assert first != second
    assert hasher.verify(ADMIN_PASSWORD, first)
    assert hasher.verify(ADMIN_PASSWORD, second)
    assert not hasher.verify("not-it", first)


def test_a_malformed_stored_hash_reads_as_no_match_rather_than_an_error() -> None:
    assert BcryptPasswordHasher(rounds=4).verify(ADMIN_PASSWORD, "not-a-bcrypt-hash") is False


def test_the_token_codec_reports_expiry_and_tampering_separately(settings: Settings) -> None:
    codec = JwtSessionTokenCodec(settings)
    identity = IdentityContext(
        user_id="1", email="a@example.com", display_name="A", role=UserRole.USER
    )
    token = codec.issue(identity, now=START)

    with pytest.raises(SessionTokenError) as expired:
        codec.decode(token.value, now=START + timedelta(minutes=settings.session_ttl_minutes + 1))
    assert expired.value.failure is AuthFailure.SESSION_EXPIRED

    with pytest.raises(SessionTokenError) as invalid:
        codec.decode(token.value + "tamper", now=START)
    assert invalid.value.failure is AuthFailure.SESSION_INVALID
