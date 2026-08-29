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

UPLOADED_FILES = """
CREATE TABLE IF NOT EXISTS uploaded_files (
    id              TEXT PRIMARY KEY,
    owner_id        TEXT NOT NULL,
    owner_email     TEXT NOT NULL,
    file_name       TEXT NOT NULL,
    document_type   TEXT NOT NULL,
    content_type    TEXT NOT NULL,
    size_bytes      INTEGER NOT NULL,
    storage_key     TEXT NOT NULL,
    lifecycle       TEXT NOT NULL,
    coverage        TEXT NOT NULL DEFAULT '',
    error_message   TEXT,
    chunk_count     INTEGER NOT NULL DEFAULT 0,
    created_at      TEXT NOT NULL,
    uploaded_at     TEXT,
    parsed_at       TEXT,
    indexed_at      TEXT,
    deleted_at      TEXT,
    cancelled       INTEGER NOT NULL DEFAULT 0
)
"""

UPLOADED_FILES_OWNER = """
CREATE INDEX IF NOT EXISTS idx_uploaded_files_owner ON uploaded_files (owner_id)
"""

EVIDENCE_CHUNKS = """
CREATE TABLE IF NOT EXISTS evidence_chunks (
    id           TEXT PRIMARY KEY,
    file_id      TEXT NOT NULL,
    fields       TEXT NOT NULL,
    text         TEXT NOT NULL,
    source_file  TEXT NOT NULL,
    location     TEXT NOT NULL,
    vector_id    TEXT,
    FOREIGN KEY (file_id) REFERENCES uploaded_files(id)
)
"""

EVIDENCE_CHUNKS_FILE = """
CREATE INDEX IF NOT EXISTS idx_evidence_chunks_file ON evidence_chunks (file_id)
"""

FEEDBACK_RECORDS = """
CREATE TABLE IF NOT EXISTS feedback_records (
    id                 TEXT PRIMARY KEY,
    created_at         TEXT NOT NULL,
    actor_id           TEXT NOT NULL,
    actor_email        TEXT NOT NULL,
    actor_name         TEXT NOT NULL,
    stars              REAL NOT NULL,
    rating_10          REAL NOT NULL,
    tags               TEXT NOT NULL DEFAULT '',
    comment            TEXT,
    query              TEXT NOT NULL,
    answer_summary     TEXT NOT NULL,
    self_eval_status   TEXT NOT NULL,
    self_eval_error    TEXT,
    relevance          INTEGER,
    accuracy           INTEGER,
    completeness       INTEGER,
    traceability       INTEGER,
    actionability      INTEGER
)
"""

FEEDBACK_RECORDS_CREATED = """
CREATE INDEX IF NOT EXISTS idx_feedback_records_created ON feedback_records (created_at)
"""

NEW_ISSUES = """
CREATE TABLE IF NOT EXISTS new_issues (
    id               TEXT PRIMARY KEY,
    created_at       TEXT NOT NULL,
    actor_id         TEXT NOT NULL,
    actor_email      TEXT NOT NULL,
    actor_name       TEXT NOT NULL,
    query            TEXT NOT NULL,
    answer_summary   TEXT NOT NULL,
    linked_evidence  TEXT NOT NULL DEFAULT '',
    fields_json      TEXT NOT NULL,
    status           TEXT NOT NULL,
    file_id          TEXT,
    coverage         TEXT NOT NULL DEFAULT '',
    document_type    TEXT NOT NULL DEFAULT 'issue'
)
"""

NEW_ISSUES_CREATED = """
CREATE INDEX IF NOT EXISTS idx_new_issues_created ON new_issues (created_at)
"""

STATEMENTS: tuple[str, ...] = (
    USER_ACCOUNTS,
    AUDIT_EVENTS,
    AUDIT_EVENTS_OCCURRED_AT,
    SMTP_SETTINGS,
    USER_PREFERENCES,
    UPLOADED_FILES,
    UPLOADED_FILES_OWNER,
    EVIDENCE_CHUNKS,
    EVIDENCE_CHUNKS_FILE,
    FEEDBACK_RECORDS,
    FEEDBACK_RECORDS_CREATED,
    NEW_ISSUES,
    NEW_ISSUES_CREATED,
)


def ensure_schema(connection: sqlite3.Connection) -> None:
    for statement in STATEMENTS:
        connection.execute(statement)
