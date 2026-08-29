"""Uploaded file metadata and evidence chunks (`FR-FILES-004`)."""

from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import UTC, datetime
from typing import Any

from app.domain.files import (
    DocumentType,
    EvidenceChunk,
    FieldCoverage,
    FileLifecycle,
    StoredFile,
)
from app.persistence.schema import ensure_schema
from app.persistence.sqlite import SqliteConnectionProvider

COVERAGE_COUNT_SQL = (
    "(LENGTH(coverage) - LENGTH(REPLACE(coverage, ',', ''))"
    " + CASE WHEN coverage = '' THEN 0 ELSE 1 END)"
)


@dataclass(frozen=True, slots=True)
class FileQuery:
    owner_id: str | None = None
    q: str | None = None
    lifecycle: FileLifecycle | None = None
    not_analyzed: bool = False
    document_type: DocumentType | None = None
    min_coverage: int | None = None
    max_coverage: int | None = None
    include_deleted: bool = False


def _parse_timestamp(value: str | None) -> datetime | None:
    if not value:
        return None
    parsed = datetime.fromisoformat(value)
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=UTC)


def _coverage(raw: str) -> FieldCoverage:
    covered = tuple(part for part in raw.split(",") if part)
    return FieldCoverage(covered)


def _row_to_file(row: Any) -> StoredFile:
    return StoredFile(
        id=str(row["id"]),
        owner_id=str(row["owner_id"]),
        owner_email=str(row["owner_email"]),
        file_name=str(row["file_name"]),
        document_type=DocumentType(str(row["document_type"])),
        content_type=str(row["content_type"]),
        size_bytes=int(row["size_bytes"]),
        storage_key=str(row["storage_key"]),
        lifecycle=FileLifecycle(str(row["lifecycle"])),
        coverage=_coverage(str(row["coverage"] or "")),
        error_message=str(row["error_message"]) if row["error_message"] else None,
        chunk_count=int(row["chunk_count"]),
        created_at=_parse_timestamp(row["created_at"]),
        uploaded_at=_parse_timestamp(row["uploaded_at"]),
        parsed_at=_parse_timestamp(row["parsed_at"]),
        indexed_at=_parse_timestamp(row["indexed_at"]),
        deleted_at=_parse_timestamp(row["deleted_at"]),
        cancelled=bool(row["cancelled"]),
    )


def _row_to_chunk(row: Any) -> EvidenceChunk:
    return EvidenceChunk(
        id=str(row["id"]),
        file_id=str(row["file_id"]),
        fields=tuple(part for part in str(row["fields"] or "").split(",") if part),
        text=str(row["text"]),
        source_file=str(row["source_file"]),
        location=str(row["location"]),
        vector_id=str(row["vector_id"]) if row["vector_id"] else None,
    )


class SqliteFileRepository:
    def __init__(self, connections: SqliteConnectionProvider) -> None:
        self._connections = connections

    def initialize(self) -> None:
        with self._connections.session() as connection:
            ensure_schema(connection)

    def save(self, stored: StoredFile) -> StoredFile:
        created = stored.created_at or datetime.now(tz=UTC)
        record = stored if stored.created_at else replace(stored, created_at=created)
        with self._connections.session() as connection:
            connection.execute(
                """
                INSERT INTO uploaded_files (
                    id, owner_id, owner_email, file_name, document_type, content_type,
                    size_bytes, storage_key, lifecycle, coverage, error_message, chunk_count,
                    created_at, uploaded_at, parsed_at, indexed_at, deleted_at, cancelled
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(id) DO UPDATE SET
                    owner_id = excluded.owner_id,
                    owner_email = excluded.owner_email,
                    file_name = excluded.file_name,
                    document_type = excluded.document_type,
                    content_type = excluded.content_type,
                    size_bytes = excluded.size_bytes,
                    storage_key = excluded.storage_key,
                    lifecycle = excluded.lifecycle,
                    coverage = excluded.coverage,
                    error_message = excluded.error_message,
                    chunk_count = excluded.chunk_count,
                    created_at = excluded.created_at,
                    uploaded_at = excluded.uploaded_at,
                    parsed_at = excluded.parsed_at,
                    indexed_at = excluded.indexed_at,
                    deleted_at = excluded.deleted_at,
                    cancelled = excluded.cancelled
                """,
                (
                    record.id,
                    record.owner_id,
                    record.owner_email,
                    record.file_name,
                    record.document_type.value,
                    record.content_type,
                    record.size_bytes,
                    record.storage_key,
                    record.lifecycle.value,
                    ",".join(record.coverage.covered),
                    record.error_message,
                    record.chunk_count,
                    created.isoformat(),
                    record.uploaded_at.isoformat() if record.uploaded_at else None,
                    record.parsed_at.isoformat() if record.parsed_at else None,
                    record.indexed_at.isoformat() if record.indexed_at else None,
                    record.deleted_at.isoformat() if record.deleted_at else None,
                    1 if record.cancelled else 0,
                ),
            )
        return record

    def get(self, file_id: str) -> StoredFile | None:
        with self._connections.session() as connection:
            row = connection.execute(
                "SELECT * FROM uploaded_files WHERE id = ?",
                (file_id,),
            ).fetchone()
        return _row_to_file(row) if row is not None else None

    def list_files(self, query: FileQuery) -> tuple[StoredFile, ...]:
        clauses: list[str] = []
        params: list[object] = []
        if query.owner_id is not None:
            clauses.append("owner_id = ?")
            params.append(query.owner_id)
        if query.q:
            clauses.append("file_name LIKE ? COLLATE NOCASE")
            params.append(f"%{query.q}%")
        if query.lifecycle is not None:
            clauses.append("lifecycle = ?")
            params.append(query.lifecycle.value)
        elif query.not_analyzed:
            clauses.append("lifecycle NOT IN ('ready', 'error', 'deleted')")
        if query.document_type is not None:
            clauses.append("document_type = ?")
            params.append(query.document_type.value)
        if not query.include_deleted and query.lifecycle is not FileLifecycle.DELETED:
            clauses.append("lifecycle != 'deleted'")
        if query.min_coverage is not None:
            clauses.append(f"{COVERAGE_COUNT_SQL} >= ?")
            params.append(query.min_coverage)
        if query.max_coverage is not None:
            clauses.append(f"{COVERAGE_COUNT_SQL} <= ?")
            params.append(query.max_coverage)
        where = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        with self._connections.session() as connection:
            rows = connection.execute(
                f"SELECT * FROM uploaded_files {where} ORDER BY created_at DESC",
                params,
            ).fetchall()
        return tuple(_row_to_file(row) for row in rows)

    def list_deleted(self) -> tuple[StoredFile, ...]:
        with self._connections.session() as connection:
            rows = connection.execute(
                "SELECT * FROM uploaded_files WHERE lifecycle = 'deleted'"
            ).fetchall()
        return tuple(_row_to_file(row) for row in rows)

    def replace_chunks(self, file_id: str, chunks: tuple[EvidenceChunk, ...]) -> None:
        with self._connections.session() as connection:
            connection.execute("DELETE FROM evidence_chunks WHERE file_id = ?", (file_id,))
            for chunk in chunks:
                connection.execute(
                    """
                    INSERT INTO evidence_chunks (
                        id, file_id, fields, text, source_file, location, vector_id
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        chunk.id,
                        chunk.file_id,
                        ",".join(chunk.fields),
                        chunk.text,
                        chunk.source_file,
                        chunk.location,
                        chunk.vector_id,
                    ),
                )

    def chunks_for(self, file_id: str) -> tuple[EvidenceChunk, ...]:
        with self._connections.session() as connection:
            rows = connection.execute(
                "SELECT * FROM evidence_chunks WHERE file_id = ? ORDER BY location",
                (file_id,),
            ).fetchall()
        return tuple(_row_to_chunk(row) for row in rows)

    def all_chunks(self) -> tuple[EvidenceChunk, ...]:
        with self._connections.session() as connection:
            rows = connection.execute(
                "SELECT * FROM evidence_chunks ORDER BY source_file, location"
            ).fetchall()
        return tuple(_row_to_chunk(row) for row in rows)

    def delete_record(self, file_id: str) -> None:
        with self._connections.session() as connection:
            connection.execute("DELETE FROM evidence_chunks WHERE file_id = ?", (file_id,))
            connection.execute("DELETE FROM uploaded_files WHERE id = ?", (file_id,))
