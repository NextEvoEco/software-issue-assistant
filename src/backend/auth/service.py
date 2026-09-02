from __future__ import annotations

from typing import Any

from app.persistence import SQLiteRepository
from auth.jwt import JWTService
from auth.authz import ALLOWED_ROLES
from auth.models import AccountStatus, AuthenticatedUser
from auth.security import hash_password, verify_password


USERS_COLLECTION = "users"


class InvalidCredentialsError(ValueError):
    pass


class InactiveAccountError(PermissionError):
    pass


class AccountLockedError(PermissionError):
    def __init__(self, payload: dict[str, Any]) -> None:
        super().__init__("Account is locked.")
        self.payload = payload


class AuthenticationService:
    def __init__(self, repository: SQLiteRepository, jwt_service: JWTService) -> None:
        self.repository = repository
        self.jwt_service = jwt_service

    def create_user(
        self,
        user_id: str,
        email: str,
        password: str,
        role: str = "user",
        status: AccountStatus = AccountStatus.ACTIVE,
        locked_details: dict[str, Any] | None = None,
    ) -> AuthenticatedUser:
        if role not in ALLOWED_ROLES:
            raise ValueError(f"Unsupported role: {role}")
        payload = {
            "email": email.lower(),
            "password_hash": hash_password(password),
            "role": role,
            "status": status.value,
            "locked_details": locked_details or {},
        }
        self.repository.upsert(USERS_COLLECTION, user_id, payload)
        return AuthenticatedUser(user_id=user_id, email=email.lower(), role=role, status=status)

    def authenticate(self, email: str, password: str) -> tuple[AuthenticatedUser, str]:
        record = self._find_user_by_email(email)
        if record is None or not verify_password(password, record.payload["password_hash"]):
            raise InvalidCredentialsError("Invalid credentials.")

        status = AccountStatus(record.payload["status"])
        if status == AccountStatus.INACTIVE:
            raise InactiveAccountError("Account is inactive.")
        if status == AccountStatus.LOCKED:
            raise AccountLockedError(record.payload.get("locked_details", {}))

        user = AuthenticatedUser(
            user_id=record.record_id,
            email=record.payload["email"],
            role=record.payload["role"],
            status=status,
        )
        token = self.jwt_service.issue(user.user_id, {"email": user.email, "role": user.role})
        return user, token

    def validate_session(self, token: str) -> AuthenticatedUser:
        payload = self.jwt_service.validate(token)
        subject = payload.get("sub")
        if not isinstance(subject, str):
            raise InvalidCredentialsError("Invalid session subject.")

        record = self.repository.get(USERS_COLLECTION, subject)
        if record is None:
            raise InvalidCredentialsError("Session user no longer exists.")
        status = AccountStatus(record.payload["status"])
        if status != AccountStatus.ACTIVE:
            raise InvalidCredentialsError("Session user is not active.")

        return AuthenticatedUser(
            user_id=record.record_id,
            email=record.payload["email"],
            role=record.payload["role"],
            status=status,
        )

    def _find_user_by_email(self, email: str):
        normalized_email = email.lower()
        for record in self.repository.list(USERS_COLLECTION):
            if record.payload.get("email") == normalized_email:
                return record
        return None
