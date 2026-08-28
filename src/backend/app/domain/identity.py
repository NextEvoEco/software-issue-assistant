"""Identity, account lifecycle, and session records.

A single role per account (`FR-AUTH-006`) and three account statuses
(`FR-AUTH-011`). Nothing here knows about HTTP, SQL, or JWT encoding.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum


class UserRole(StrEnum):
    ADMIN = "admin"
    USER = "user"


class AccountStatus(StrEnum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    LOCKED = "locked"


class AuthFailure(StrEnum):
    """The distinguishable ways authentication can fail (`STS-TC-UNIT-001`)."""

    INVALID_CREDENTIALS = "invalid_credentials"
    ACCOUNT_INACTIVE = "account_inactive"
    ACCOUNT_LOCKED = "account_locked"
    SESSION_EXPIRED = "session_expired"
    SESSION_INVALID = "session_invalid"


@dataclass(frozen=True, slots=True)
class UserAccount:
    """A stored account.

    `password_hash` is the only credential representation that ever exists in memory
    after registration; plaintext is never held on this record (`NFR-SEC-002`).
    """

    id: str
    email: str
    display_name: str
    role: UserRole
    status: AccountStatus
    password_hash: str
    failed_login_attempts: int = 0
    locked_at: datetime | None = None
    lock_expires_at: datetime | None = None
    last_login_at: datetime | None = None

    def lock_has_expired(self, now: datetime) -> bool:
        return self.lock_expires_at is not None and now >= self.lock_expires_at


@dataclass(frozen=True, slots=True)
class IdentityContext:
    """Who the caller is, as resolved from a session token."""

    user_id: str
    email: str
    display_name: str
    role: UserRole

    @property
    def is_admin(self) -> bool:
        return self.role is UserRole.ADMIN


@dataclass(frozen=True, slots=True)
class SessionToken:
    value: str
    expires_at: datetime


@dataclass(frozen=True, slots=True)
class AuthenticatedSession:
    identity: IdentityContext
    token: SessionToken


@dataclass(frozen=True, slots=True)
class AccountLockState:
    """Everything `docs/design/account_locked.html` has to display."""

    email: str
    locked_at: datetime
    failed_attempts: int
    unlocks_at: datetime | None
