from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Any

from app.persistence.database import SQLiteDatabase


BLOCKED_COLLECTIONS = {
    "conversation",
    "conversation_history",
    "conversation_transcript",
    "conversation_transcripts",
    "transcript",
    "transcripts",
}


class ConversationTranscriptPersistenceError(ValueError):
    pass


@dataclass(frozen=True)
class RepositoryRecord:
    collection: str
    record_id: str
    payload: dict[str, Any]
    created_at: str
    updated_at: str


class SQLiteRepository:
    """Collection-scoped repository over SQLite structured records."""

    def __init__(self, database: SQLiteDatabase) -> None:
        self.database = database
        self.database.initialize()

    def upsert(self, collection: str, record_id: str, payload: dict[str, Any]) -> RepositoryRecord:
        self._validate_collection(collection)
        now = datetime.now(UTC).isoformat()
        encoded_payload = json.dumps(payload, sort_keys=True)

        existing = self.get(collection, record_id)
        created_at = existing.created_at if existing else now

        with self.database.connection() as connection:
            connection.execute(
                """
                INSERT INTO records(collection, record_id, payload, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(collection, record_id)
                DO UPDATE SET payload = excluded.payload, updated_at = excluded.updated_at
                """,
                (collection, record_id, encoded_payload, created_at, now),
            )

        return RepositoryRecord(collection, record_id, payload, created_at, now)

    def get(self, collection: str, record_id: str) -> RepositoryRecord | None:
        self._validate_collection(collection)
        with self.database.connection() as connection:
            row = connection.execute(
                """
                SELECT collection, record_id, payload, created_at, updated_at
                FROM records
                WHERE collection = ? AND record_id = ?
                """,
                (collection, record_id),
            ).fetchone()

        if row is None:
            return None
        return self._decode(row)

    def list(self, collection: str) -> list[RepositoryRecord]:
        self._validate_collection(collection)
        with self.database.connection() as connection:
            rows = connection.execute(
                """
                SELECT collection, record_id, payload, created_at, updated_at
                FROM records
                WHERE collection = ?
                ORDER BY created_at, record_id
                """,
                (collection,),
            ).fetchall()

        return [self._decode(row) for row in rows]

    def delete(self, collection: str, record_id: str) -> bool:
        self._validate_collection(collection)
        with self.database.connection() as connection:
            cursor = connection.execute(
                """
                DELETE FROM records
                WHERE collection = ? AND record_id = ?
                """,
                (collection, record_id),
            )
            return cursor.rowcount > 0

    @staticmethod
    def _validate_collection(collection: str) -> None:
        normalized = collection.strip().lower()
        if normalized in BLOCKED_COLLECTIONS:
            raise ConversationTranscriptPersistenceError(
                "Conversation transcripts must not be persisted by the foundation repository."
            )

    @staticmethod
    def _decode(row) -> RepositoryRecord:
        return RepositoryRecord(
            collection=row["collection"],
            record_id=row["record_id"],
            payload=json.loads(row["payload"]),
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )

