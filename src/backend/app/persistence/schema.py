"""SQLite schema bootstrap.

Each feature task appends its own statements here. Statements must be idempotent:
`ensure_schema` runs on every application start, and a self-hosted operator upgrades by
restarting, not by running a migration tool.
"""

from __future__ import annotations

import sqlite3

USER_ACCOUNTS = """
CREATE TABLE IF NOT EXISTS user_accounts (
    id                    TEXT PRIMARY KEY,
    email                 TEXT NOT NULL UNIQUE COLLATE NOCASE,
    display_name          TEXT NOT NULL,
    role                  TEXT NOT NULL CHECK (role IN ('admin', 'user')),
    status                TEXT NOT NULL CHECK (status IN ('active', 'inactive', 'locked')),
    password_hash         TEXT NOT NULL,
    failed_login_attempts INTEGER NOT NULL DEFAULT 0,
    locked_at             TEXT,
    lock_expires_at       TEXT,
    last_login_at         TEXT,
    created_at            TEXT NOT NULL
)
"""

AUDIT_EVENTS = """
CREATE TABLE IF NOT EXISTS audit_events (
    id           TEXT PRIMARY KEY,
    occurred_at  TEXT NOT NULL,
    event_type   TEXT NOT NULL,
    result       TEXT NOT NULL,
    actor_email  TEXT,
    actor_id     TEXT,
    ip_address   TEXT,
    detail       TEXT
)
"""

AUDIT_EVENTS_OCCURRED_AT = """
CREATE INDEX IF NOT EXISTS idx_audit_events_occurred_at ON audit_events (occurred_at)
"""

SMTP_SETTINGS = """
CREATE TABLE IF NOT EXISTS smtp_settings (
    id              INTEGER PRIMARY KEY CHECK (id = 1),
    host            TEXT NOT NULL,
    port            INTEGER NOT NULL,
    username        TEXT NOT NULL DEFAULT '',
    password        TEXT,
    encryption      TEXT NOT NULL CHECK (encryption IN ('starttls', 'ssl', 'none')),
    display_name    TEXT NOT NULL DEFAULT '',
    sender_email    TEXT NOT NULL DEFAULT '',
    last_tested_at  TEXT
)
"""

USER_PREFERENCES = """
CREATE TABLE IF NOT EXISTS user_preferences (
    user_id              TEXT PRIMARY KEY,
    locale               TEXT NOT NULL,
    theme                TEXT NOT NULL,
    avatar_key           TEXT,
    avatar_content_type  TEXT
)
"""

STATEMENTS: tuple[str, ...] = (
    USER_ACCOUNTS,
    AUDIT_EVENTS,
    AUDIT_EVENTS_OCCURRED_AT,
    SMTP_SETTINGS,
    USER_PREFERENCES,
)


def ensure_schema(connection: sqlite3.Connection) -> None:
    for statement in STATEMENTS:
        connection.execute(statement)
