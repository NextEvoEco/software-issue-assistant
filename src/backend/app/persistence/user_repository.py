"""User account repository.

Translates between SQLite rows and :class:`~app.domain.identity.UserAccount`. Callers
never see a row, a cursor, or a SQL string.
"""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from datetime import UTC, datetime

from app.domain.identity import AccountStatus, UserAccount, UserRole
from app.persistence.schema import ensure_schema
from app.persistence.sqlite import SqliteConnectionProvider

_COLUMNS = """
    id, email, display_name, role, status, password_hash,
    failed_login_attempts, locked_at, lock_expires_at, last_login_at
"""


def _parse_timestamp(value: str | None) -> datetime | None:
    if value is None:
        return None
    parsed = datetime.fromisoformat(value)
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=UTC)


def _format_timestamp(value: datetime | None) -> str | None:
    return value.isoformat() if value is not None else None


def _to_account(row: sqlite3.Row) -> UserAccount:
    return UserAccount(
        id=row["id"],
        email=row["email"],
        display_name=row["display_name"],
        role=UserRole(row["role"]),
        status=AccountStatus(row["status"]),
        password_hash=row["password_hash"],
        failed_login_attempts=row["failed_login_attempts"],
        locked_at=_parse_timestamp(row["locked_at"]),
        lock_expires_at=_parse_timestamp(row["lock_expires_at"]),
        last_login_at=_parse_timestamp(row["last_login_at"]),
    )


class SqliteUserRepository:
    def __init__(self, connections: SqliteConnectionProvider) -> None:
        self._connections = connections

    def initialize(self) -> None:
        with self._connections.session() as connection:
            ensure_schema(connection)

    def add(self, account: UserAccount, *, created_at: datetime) -> None:
        with self._connections.session() as connection:
            connection.execute(
                """
                INSERT INTO user_accounts (
                    id, email, display_name, role, status, password_hash,
                    failed_login_attempts, locked_at, lock_expires_at, last_login_at, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    account.id,
                    account.email,
                    account.display_name,
                    account.role.value,
                    account.status.value,
                    account.password_hash,
                    account.failed_login_attempts,
                    _format_timestamp(account.locked_at),
                    _format_timestamp(account.lock_expires_at),
                    _format_timestamp(account.last_login_at),
                    created_at.isoformat(),
                ),
            )

    def find_by_email(self, email: str) -> UserAccount | None:
        with self._connections.session() as connection:
            row = connection.execute(
                f"SELECT {_COLUMNS} FROM user_accounts WHERE email = ? COLLATE NOCASE",
                (email,),
            ).fetchone()
        return _to_account(row) if row else None

    def find_by_id(self, user_id: str) -> UserAccount | None:
        with self._connections.session() as connection:
            row = connection.execute(
                f"SELECT {_COLUMNS} FROM user_accounts WHERE id = ?",
                (user_id,),
            ).fetchone()
        return _to_account(row) if row else None

    def save_login_state(self, account: UserAccount) -> None:
        """Persists only the fields the login flow is allowed to change."""
        with self._connections.session() as connection:
            connection.execute(
                """
                UPDATE user_accounts
                   SET status = ?,
                       failed_login_attempts = ?,
                       locked_at = ?,
                       lock_expires_at = ?,
                       last_login_at = ?
                 WHERE id = ?
                """,
                (
                    account.status.value,
                    account.failed_login_attempts,
                    _format_timestamp(account.locked_at),
                    _format_timestamp(account.lock_expires_at),
                    _format_timestamp(account.last_login_at),
                    account.id,
                ),
            )

    def count(self) -> int:
        with self._connections.session() as connection:
            row = connection.execute("SELECT COUNT(*) AS total FROM user_accounts").fetchone()
        return int(row["total"])

    def list_accounts(
        self,
        *,
        email: str | None = None,
        role: UserRole | None = None,
        status: AccountStatus | None = None,
    ) -> tuple[UserAccount, ...]:
        clauses: list[str] = []
        params: list[object] = []
        if email:
            clauses.append("email LIKE ? COLLATE NOCASE")
            params.append(f"%{email}%")
        if role is not None:
            clauses.append("role = ?")
            params.append(role.value)
        if status is not None:
            clauses.append("status = ?")
            params.append(status.value)
        where = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        with self._connections.session() as connection:
            rows = connection.execute(
                f"SELECT {_COLUMNS} FROM user_accounts {where} ORDER BY email COLLATE NOCASE",
                params,
            ).fetchall()
        return tuple(_to_account(row) for row in rows)

    def counts(self) -> AccountCounts:
        with self._connections.session() as connection:
            row = connection.execute(
                """
                SELECT
                    COUNT(*) AS total,
                    SUM(CASE WHEN status = 'active' THEN 1 ELSE 0 END) AS active,
                    SUM(CASE WHEN status = 'inactive' THEN 1 ELSE 0 END) AS inactive,
                    SUM(CASE WHEN role = 'admin' THEN 1 ELSE 0 END) AS admin
                FROM user_accounts
                """
            ).fetchone()
        return AccountCounts(
            total=int(row["total"] or 0),
            active=int(row["active"] or 0),
            inactive=int(row["inactive"] or 0),
            admin=int(row["admin"] or 0),
        )

    def count_admins(self) -> int:
        with self._connections.session() as connection:
            row = connection.execute(
                "SELECT COUNT(*) AS total FROM user_accounts "
                "WHERE role = 'admin' AND status = 'active'"
            ).fetchone()
        return int(row["total"])

    def save_account(self, account: UserAccount) -> None:
        """Persists role, status, password hash, and lock fields after an admin change."""
        with self._connections.session() as connection:
            connection.execute(
                """
                UPDATE user_accounts
                   SET display_name = ?,
                       role = ?,
                       status = ?,
                       password_hash = ?,
                       failed_login_attempts = ?,
                       locked_at = ?,
                       lock_expires_at = ?
                 WHERE id = ?
                """,
                (
                    account.display_name,
                    account.role.value,
                    account.status.value,
                    account.password_hash,
                    account.failed_login_attempts,
                    _format_timestamp(account.locked_at),
                    _format_timestamp(account.lock_expires_at),
                    account.id,
                ),
            )


@dataclass(frozen=True, slots=True)
class AccountCounts:
    total: int
    active: int
    inactive: int
    admin: int
