"""Admin account management (`SDS-CMP-003`, `FR-AUTH-009`, `FR-AUTH-010`).

Authorization is enforced at the API boundary. This service records every account
change on the shared audit contract and asks the mail adapter to notify; a mail
failure is recorded and returned without rolling back the account change
(`DC-AUTH-002`).
"""

from __future__ import annotations

import uuid
from collections.abc import Callable
from dataclasses import dataclass, replace
from datetime import UTC, datetime

from app.adapters.contracts import AuditRecorder, MailSender, PasswordHasher
from app.domain.audit import AuditEvent, AuditEventType, AuditResult
from app.domain.identity import AccountStatus, IdentityContext, UserAccount, UserRole
from app.domain.mail import MailDeliveryError
from app.domain.results import Outcome, OutcomeStatus
from app.persistence.user_repository import AccountCounts, SqliteUserRepository

Clock = Callable[[], datetime]


def utc_now() -> datetime:
    return datetime.now(tz=UTC)


@dataclass(frozen=True, slots=True)
class AccountList:
    accounts: tuple[UserAccount, ...]
    counts: AccountCounts


@dataclass(frozen=True, slots=True)
class AccountChange:
    account: UserAccount
    mail_delivered: bool
    mail_error: str | None = None


class AccountAdminService:
    def __init__(
        self,
        *,
        users: SqliteUserRepository,
        password_hasher: PasswordHasher,
        audit: AuditRecorder,
        mail: MailSender,
        clock: Clock = utc_now,
    ) -> None:
        self._users = users
        self._hasher = password_hasher
        self._audit = audit
        self._mail = mail
        self._clock = clock

    def list_accounts(
        self,
        *,
        email: str | None = None,
        role: UserRole | None = None,
        status: AccountStatus | None = None,
    ) -> AccountList:
        return AccountList(
            accounts=self._users.list_accounts(email=email, role=role, status=status),
            counts=self._users.counts(),
        )

    def create_account(
        self,
        *,
        actor: IdentityContext,
        email: str,
        password: str,
        role: UserRole,
        ip_address: str | None,
        display_name: str | None = None,
    ) -> Outcome[AccountChange]:
        if not email.strip() or not password:
            return Outcome.failure(
                OutcomeStatus.VALIDATION_FAILURE,
                "email and password are required",
                {"email": "required"} if not email.strip() else {"password": "required"},
            )
        if self._users.find_by_email(email):
            return Outcome.failure(
                OutcomeStatus.VALIDATION_FAILURE,
                "an account with that email already exists",
                {"email": "duplicate"},
            )

        account = UserAccount(
            id=str(uuid.uuid4()),
            email=email.strip(),
            display_name=(display_name or email.split("@", 1)[0]).strip(),
            role=role,
            status=AccountStatus.ACTIVE,
            password_hash=self._hasher.hash(password),
        )
        self._users.add(account, created_at=self._clock())
        self._record(
            AuditEventType.ACCOUNT_CREATED,
            actor,
            ip_address,
            f"created {account.email} as {account.role.value}",
        )
        mail = self._notify(
            to=account.email,
            subject="Your Software Issue Assistant account",
            body=(
                f"An administrator created an account for {account.email} "
                f"with the {account.role.value} role."
            ),
            actor=actor,
            ip_address=ip_address,
        )
        return Outcome.success(
            AccountChange(account=account, mail_delivered=mail[0], mail_error=mail[1])
        )

    def change_role(
        self,
        *,
        actor: IdentityContext,
        account_id: str,
        role: UserRole,
        ip_address: str | None,
    ) -> Outcome[AccountChange]:
        account = self._users.find_by_id(account_id)
        if account is None:
            return self._missing()
        if account.role is role:
            return Outcome.success(AccountChange(account=account, mail_delivered=True))
        if (
            account.role is UserRole.ADMIN
            and role is UserRole.USER
            and self._users.count_admins() <= 1
        ):
            return Outcome.failure(
                OutcomeStatus.VALIDATION_FAILURE,
                "the last active administrator cannot be demoted",
                {"role": "last_admin"},
            )
        updated = replace(account, role=role)
        self._users.save_account(updated)
        self._record(
            AuditEventType.ROLE_CHANGED,
            actor,
            ip_address,
            f"{updated.email} role {account.role.value} -> {role.value}",
        )
        return Outcome.success(AccountChange(account=updated, mail_delivered=True))

    def set_status(
        self,
        *,
        actor: IdentityContext,
        account_id: str,
        status: AccountStatus,
        ip_address: str | None,
    ) -> Outcome[AccountChange]:
        account = self._users.find_by_id(account_id)
        if account is None:
            return self._missing()
        if status is AccountStatus.LOCKED:
            return Outcome.failure(
                OutcomeStatus.VALIDATION_FAILURE,
                "accounts are locked by failed-login protection, not by admin assignment",
                {"status": "locked_is_not_assignable"},
            )
        if (
            account.role is UserRole.ADMIN
            and status is AccountStatus.INACTIVE
            and self._users.count_admins() <= 1
        ):
            return Outcome.failure(
                OutcomeStatus.VALIDATION_FAILURE,
                "the last active administrator cannot be deactivated",
                {"status": "last_admin"},
            )
        updated = replace(
            account,
            status=status,
            failed_login_attempts=0,
            locked_at=None,
            lock_expires_at=None,
        )
        self._users.save_account(updated)
        self._record(
            AuditEventType.ACCOUNT_STATUS_CHANGED,
            actor,
            ip_address,
            f"{updated.email} status {account.status.value} -> {status.value}",
        )
        return Outcome.success(AccountChange(account=updated, mail_delivered=True))

    def unlock(
        self,
        *,
        actor: IdentityContext,
        account_id: str,
        ip_address: str | None,
    ) -> Outcome[AccountChange]:
        return self.set_status(
            actor=actor,
            account_id=account_id,
            status=AccountStatus.ACTIVE,
            ip_address=ip_address,
        )

    def reset_password(
        self,
        *,
        actor: IdentityContext,
        account_id: str,
        password: str,
        ip_address: str | None,
    ) -> Outcome[AccountChange]:
        if not password:
            return Outcome.failure(
                OutcomeStatus.VALIDATION_FAILURE,
                "password is required",
                {"password": "required"},
            )
        account = self._users.find_by_id(account_id)
        if account is None:
            return self._missing()
        updated = replace(account, password_hash=self._hasher.hash(password))
        self._users.save_account(updated)
        self._record(
            AuditEventType.PASSWORD_RESET,
            actor,
            ip_address,
            f"password reset for {updated.email}",
        )
        mail = self._notify(
            to=updated.email,
            subject="Your Software Issue Assistant password was reset",
            body="An administrator reset the password on this account.",
            actor=actor,
            ip_address=ip_address,
        )
        return Outcome.success(
            AccountChange(account=updated, mail_delivered=mail[0], mail_error=mail[1])
        )

    def _notify(
        self,
        *,
        to: str,
        subject: str,
        body: str,
        actor: IdentityContext,
        ip_address: str | None,
    ) -> tuple[bool, str | None]:
        try:
            self._mail.send(to=to, subject=subject, body=body)
            return True, None
        except MailDeliveryError as error:
            self._audit.record(
                AuditEvent(
                    occurred_at=self._clock(),
                    event_type=AuditEventType.MAIL_FAILED,
                    result=AuditResult.FAILURE,
                    actor_email=actor.email,
                    actor_id=actor.user_id,
                    ip_address=ip_address,
                    detail=error.message,
                )
            )
            return False, error.message

    def _record(
        self,
        event_type: AuditEventType,
        actor: IdentityContext,
        ip_address: str | None,
        detail: str,
    ) -> None:
        self._audit.record(
            AuditEvent(
                occurred_at=self._clock(),
                event_type=event_type,
                result=AuditResult.SUCCESS,
                actor_email=actor.email,
                actor_id=actor.user_id,
                ip_address=ip_address,
                detail=detail,
            )
        )

    @staticmethod
    def _missing() -> Outcome[AccountChange]:
        return Outcome.failure(
            OutcomeStatus.VALIDATION_FAILURE,
            "account not found",
            {"account_id": "missing"},
        )
