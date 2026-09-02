from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class AccountSummary:
    user_id: str
    email: str
    role: str
    status: str
    last_login: str | None = None


@dataclass(frozen=True)
class AccountListView:
    total: int
    active: int
    inactive: int
    locked: int
    accounts: list[AccountSummary] = field(default_factory=list)
