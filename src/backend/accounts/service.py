from __future__ import annotations

import uuid

from accounts.models import AccountListView, AccountSummary
from app.persistence import SQLiteRepository
from audit import AuditService
from auth.authz import ALLOWED_ROLES, require_role
from auth.models import AccountStatus, AuthenticatedUser
from auth.security import hash_password
from mail import MailService

USERS_COLLECTION = "users"


class AccountNotFoundError(ValueError):
    pass


class AccountAdminService:
    """Admin-only account lifecycle: list/search, create, role, status, unlock, reset."""

    def __init__(
        self,
        repository: SQLiteRepository,
        audit_service: AuditService | None = None,
        mail_service: MailService | None = None,
    ) -> None:
        self.repository = repository
        self.audit_service = audit_service
        self.mail_service = mail_service

    def list_accounts(
        self,
        requester: AuthenticatedUser,
        *,
        query: str | None = None,
        role: str | None = None,
        status: str | None = None,
    ) -> AccountListView:
        require_role(requester, "admin")
        summaries = [self._summary(record) for record in self.repository.list(USERS_COLLECTION)]

        total = len(summaries)
        active = sum(1 for item in summaries if item.status == AccountStatus.ACTIVE.value)
        inactive = sum(1 for item in summaries if item.status == AccountStatus.INACTIVE.value)
        locked = sum(1 for item in summaries if item.status == AccountStatus.LOCKED.value)

        filtered = summaries
        if query:
            needle = query.strip().lower()
            filtered = [item for item in filtered if needle in item.email.lower()]
        if role:
            filtered = [item for item in filtered if item.role == role]
        if status:
            filtered = [item for item in filtered if item.status == status]

        return AccountListView(
            total=total,
            active=active,
            inactive=inactive,
            locked=locked,
            accounts=sorted(filtered, key=lambda item: item.email),
        )

    def create_account(
        self,
        requester: AuthenticatedUser,
        *,
        email: str,
        password: str,
        role: str,
    ) -> AccountSummary:
        require_role(requester, "admin")
        self._validate_role(role)
        normalized_email = email.strip().lower()
        if not normalized_email:
            raise ValueError("Email is required.")
        if self._find_by_email(normalized_email) is not None:
            raise ValueError("An account with this email already exists.")
        if not password.strip():
            raise ValueError("Initial password is required.")

        user_id = str(uuid.uuid4())
        payload = {
            "email": normalized_email,
            "password_hash": hash_password(password),
            "role": role,
            "status": AccountStatus.ACTIVE.value,
            "locked_details": {},
            "last_login": None,
        }
        self.repository.upsert(USERS_COLLECTION, user_id, payload)
        self._audit("account_create", user_id, normalized_email)
        self._notify(normalized_email, "Welcome to Software Issue Assistant", "Your account has been created.")
        return self._summary_from_payload(user_id, payload)

    def change_role(self, requester: AuthenticatedUser, user_id: str, role: str) -> AccountSummary:
        require_role(requester, "admin")
        self._validate_role(role)
        payload = self._require_payload(user_id)
        payload["role"] = role
        self.repository.upsert(USERS_COLLECTION, user_id, payload)
        self._audit("account_role_change", user_id, payload["email"])
        return self._summary_from_payload(user_id, payload)

    def set_status(self, requester: AuthenticatedUser, user_id: str, status: str) -> AccountSummary:
        require_role(requester, "admin")
        if status not in {AccountStatus.ACTIVE.value, AccountStatus.INACTIVE.value}:
            raise ValueError("Status must be active or inactive.")
        payload = self._require_payload(user_id)
        payload["status"] = status
        self.repository.upsert(USERS_COLLECTION, user_id, payload)
        self._audit(f"account_{status}", user_id, payload["email"])
        self._notify(payload["email"], "Account status changed", f"Your account status is now {status}.")
        return self._summary_from_payload(user_id, payload)

    def unlock_account(self, requester: AuthenticatedUser, user_id: str) -> AccountSummary:
        require_role(requester, "admin")
        payload = self._require_payload(user_id)
        payload["status"] = AccountStatus.ACTIVE.value
        payload["locked_details"] = {}
        self.repository.upsert(USERS_COLLECTION, user_id, payload)
        self._audit("account_unlock", user_id, payload["email"])
        return self._summary_from_payload(user_id, payload)

    def reset_password(self, requester: AuthenticatedUser, user_id: str, new_password: str) -> AccountSummary:
        require_role(requester, "admin")
        if not new_password.strip():
            raise ValueError("New password is required.")
        payload = self._require_payload(user_id)
        payload["password_hash"] = hash_password(new_password)
        self.repository.upsert(USERS_COLLECTION, user_id, payload)
        self._audit("account_password_reset", user_id, payload["email"])
        self._notify(payload["email"], "Password reset", "Your password has been reset by an administrator.")
        return self._summary_from_payload(user_id, payload)

    def _require_payload(self, user_id: str) -> dict:
        record = self.repository.get(USERS_COLLECTION, user_id)
        if record is None:
            raise AccountNotFoundError("Account not found.")
        return dict(record.payload)

    def _find_by_email(self, email: str):
        for record in self.repository.list(USERS_COLLECTION):
            if record.payload.get("email") == email:
                return record
        return None

    def _summary(self, record) -> AccountSummary:
        return self._summary_from_payload(record.record_id, record.payload)

    @staticmethod
    def _summary_from_payload(user_id: str, payload: dict) -> AccountSummary:
        return AccountSummary(
            user_id=user_id,
            email=payload["email"],
            role=payload["role"],
            status=payload["status"],
            last_login=payload.get("last_login"),
        )

    @staticmethod
    def _validate_role(role: str) -> None:
        if role not in ALLOWED_ROLES:
            raise ValueError(f"Unsupported role: {role}")

    def _audit(self, operation: str, user_id: str, email: str) -> None:
        if self.audit_service is not None:
            self.audit_service.record_event(
                operation=operation,
                result="success",
                ip_address="internal",
                user_id=user_id,
                user_email=email,
            )

    def _notify(self, email: str, subject: str, body: str) -> None:
        # Notifications must never block the account operation (mail failures are logged in MailService).
        if self.mail_service is not None:
            self.mail_service.send_notification(email, subject, body)
