"""Authentication and session service (`CL-AUTH-001`).

Owns the login decision, failed-login lockout, session issue, session resolution, and
the audit events those produce. Returns an :class:`~app.domain.results.Outcome`; mapping
to HTTP is the API layer's job.
"""

from __future__ import annotations

import uuid
from collections.abc import Callable
from dataclasses import dataclass, replace
from datetime import UTC, datetime, timedelta

from app.adapters.contracts import AuditRecorder, PasswordHasher, SessionTokenCodec
from app.adapters.jwt_tokens import SessionTokenError
from app.domain.audit import AuditEvent, AuditEventType, AuditResult
from app.domain.identity import (
    AccountLockState,
    AccountStatus,
    AuthenticatedSession,
    AuthFailure,
    IdentityContext,
    UserAccount,
    UserRole,
)
from app.domain.results import Outcome, OutcomeStatus
from app.persistence.user_repository import SqliteUserRepository

Clock = Callable[[], datetime]


def utc_now() -> datetime:
    return datetime.now(tz=UTC)


@dataclass(frozen=True, slots=True)
class LoginRequest:
    email: str
    password: str
    ip_address: str | None = None


class AuthSessionService:
    def __init__(
        self,
        *,
        users: SqliteUserRepository,
        password_hasher: PasswordHasher,
        token_codec: SessionTokenCodec,
        audit: AuditRecorder,
        max_failed_attempts: int,
        lock_duration: timedelta,
        clock: Clock = utc_now,
    ) -> None:
        self._users = users
        self._hasher = password_hasher
        self._tokens = token_codec
        self._audit = audit
        self._max_failed_attempts = max_failed_attempts
        self._lock_duration = lock_duration
        self._clock = clock

    # -- account provisioning -------------------------------------------------
    # Account management as a product feature belongs to T03. This method exists so
    # a deployment can be seeded and so T02 has accounts to authenticate against.

    def provision_account(
        self,
        *,
        email: str,
        password: str,
        display_name: str,
        role: UserRole,
        status: AccountStatus = AccountStatus.ACTIVE,
    ) -> UserAccount:
        account = UserAccount(
            id=str(uuid.uuid4()),
            email=email,
            display_name=display_name,
            role=role,
            status=status,
            password_hash=self._hasher.hash(password),
        )
        self._users.add(account, created_at=self._clock())
        return account

    # -- login ----------------------------------------------------------------

    def authenticate_user(self, request: LoginRequest) -> Outcome[AuthenticatedSession]:
        now = self._clock()
        account = self._users.find_by_email(request.email)

        if account is None:
            # Same status and message as a wrong password: revealing which emails exist
            # would turn the login form into an account enumeration oracle.
            self._record_failure(request, None, AuthFailure.INVALID_CREDENTIALS, now)
            return self._failure(AuthFailure.INVALID_CREDENTIALS)

        account = self._release_expired_lock(account, now)

        if account.status is AccountStatus.LOCKED:
            self._record_failure(request, account, AuthFailure.ACCOUNT_LOCKED, now)
            return self._locked_failure(account)

        if account.status is AccountStatus.INACTIVE:
            self._record_failure(request, account, AuthFailure.ACCOUNT_INACTIVE, now)
            return self._failure(AuthFailure.ACCOUNT_INACTIVE)

        if not self._hasher.verify(request.password, account.password_hash):
            account = self._register_failed_attempt(account, now)
            self._record_failure(request, account, AuthFailure.INVALID_CREDENTIALS, now)
            if account.status is AccountStatus.LOCKED:
                self._audit.record(
                    AuditEvent(
                        occurred_at=now,
                        event_type=AuditEventType.ACCOUNT_LOCKED,
                        result=AuditResult.FAILURE,
                        actor_email=account.email,
                        actor_id=account.id,
                        ip_address=request.ip_address,
                        detail=f"locked after {account.failed_login_attempts} failed attempts",
                    )
                )
                return self._locked_failure(account)
            return self._failure(AuthFailure.INVALID_CREDENTIALS)

        account = replace(
            account,
            failed_login_attempts=0,
            locked_at=None,
            lock_expires_at=None,
            last_login_at=now,
        )
        self._users.save_login_state(account)

        identity = self._identity_of(account)
        token = self._tokens.issue(identity, now=now)

        self._audit.record(
            AuditEvent(
                occurred_at=now,
                event_type=AuditEventType.LOGIN_SUCCEEDED,
                result=AuditResult.SUCCESS,
                actor_email=account.email,
                actor_id=account.id,
                ip_address=request.ip_address,
            )
        )
        return Outcome.success(AuthenticatedSession(identity=identity, token=token))

    # -- session --------------------------------------------------------------

    def resolve_session(self, token: str) -> Outcome[IdentityContext]:
        try:
            identity = self._tokens.decode(token, now=self._clock())
        except SessionTokenError as error:
            return self._failure(error.failure)

        # A token stays cryptographically valid until it expires, so a deactivated or
        # locked account has to be re-checked on every request, not only at login.
        account = self._users.find_by_id(identity.user_id)
        if account is None:
            return self._failure(AuthFailure.SESSION_INVALID)
        if account.status is not AccountStatus.ACTIVE:
            failure = (
                AuthFailure.ACCOUNT_LOCKED
                if account.status is AccountStatus.LOCKED
                else AuthFailure.ACCOUNT_INACTIVE
            )
            return self._failure(failure)

        return Outcome.success(self._identity_of(account))

    def end_session(self, identity: IdentityContext, *, ip_address: str | None = None) -> None:
        """Records the logout.

        There is nothing to revoke server-side: the JWT is the session, and the client
        discards it. The audit trail is the durable part.
        """
        self._audit.record(
            AuditEvent(
                occurred_at=self._clock(),
                event_type=AuditEventType.LOGOUT,
                result=AuditResult.SUCCESS,
                actor_email=identity.email,
                actor_id=identity.user_id,
                ip_address=ip_address,
            )
        )

    # -- internals ------------------------------------------------------------

    def _release_expired_lock(self, account: UserAccount, now: datetime) -> UserAccount:
        if account.status is not AccountStatus.LOCKED or not account.lock_has_expired(now):
            return account
        unlocked = replace(
            account,
            status=AccountStatus.ACTIVE,
            failed_login_attempts=0,
            locked_at=None,
            lock_expires_at=None,
        )
        self._users.save_login_state(unlocked)
        return unlocked

    def _register_failed_attempt(self, account: UserAccount, now: datetime) -> UserAccount:
        attempts = account.failed_login_attempts + 1
        if attempts >= self._max_failed_attempts:
            updated = replace(
                account,
                status=AccountStatus.LOCKED,
                failed_login_attempts=attempts,
                locked_at=now,
                lock_expires_at=now + self._lock_duration,
            )
        else:
            updated = replace(account, failed_login_attempts=attempts)
        self._users.save_login_state(updated)
        return updated

    def _record_failure(
        self,
        request: LoginRequest,
        account: UserAccount | None,
        failure: AuthFailure,
        now: datetime,
    ) -> None:
        self._audit.record(
            AuditEvent(
                occurred_at=now,
                event_type=AuditEventType.LOGIN_FAILED,
                result=AuditResult.FAILURE,
                actor_email=account.email if account else request.email,
                actor_id=account.id if account else None,
                ip_address=request.ip_address,
                detail=failure.value,
            )
        )

    @staticmethod
    def _identity_of(account: UserAccount) -> IdentityContext:
        return IdentityContext(
            user_id=account.id,
            email=account.email,
            display_name=account.display_name,
            role=account.role,
        )

    @staticmethod
    def _failure[T](failure: AuthFailure) -> Outcome[T]:
        return Outcome.failure(
            OutcomeStatus.AUTHENTICATION_FAILURE,
            failure.value,
            {"reason": failure.value},
        )

    @staticmethod
    def _locked_failure[T](account: UserAccount) -> Outcome[T]:
        lock = AccountLockState(
            email=account.email,
            locked_at=account.locked_at or datetime.now(tz=UTC),
            failed_attempts=account.failed_login_attempts,
            unlocks_at=account.lock_expires_at,
        )
        return Outcome.failure(
            OutcomeStatus.AUTHENTICATION_FAILURE,
            AuthFailure.ACCOUNT_LOCKED.value,
            {
                "reason": AuthFailure.ACCOUNT_LOCKED.value,
                "email": lock.email,
                "locked_at": lock.locked_at.isoformat(),
                "failed_attempts": str(lock.failed_attempts),
                "unlocks_at": lock.unlocks_at.isoformat() if lock.unlocks_at else "",
            },
        )
