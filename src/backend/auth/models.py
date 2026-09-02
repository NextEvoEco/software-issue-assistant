from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class AccountStatus(StrEnum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    LOCKED = "locked"


@dataclass(frozen=True)
class AuthenticatedUser:
    user_id: str
    email: str
    role: str
    status: AccountStatus

