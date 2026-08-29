"""File upload, extraction, indexing, and retention (`SDS-CMP-005`, `FR-FILES-*`)."""

from __future__ import annotations

import uuid
from collections.abc import Callable
from dataclasses import dataclass, replace
from datetime import UTC, datetime
from pathlib import PurePosixPath

from app.adapters.contracts import AuditRecorder, FileStorage, VectorIndex
from app.adapters.document_parser import DocumentParseError, parse_document
from app.domain.audit import AuditEvent, AuditEventType, AuditResult
from app.domain.extraction import coverage_from_chunks, extract_fragments
from app.domain.files import (
    DocumentType,
    EvidenceChunk,
    FieldCoverage,
    FileLifecycle,
    StoredFile,
    UploadRejection,
    extension_of,
    validate_upload,
)
from app.domain.identity import IdentityContext
from app.domain.results import Outcome, OutcomeStatus
from app.persistence.file_repository import FileQuery, SqliteFileRepository

Clock = Callable[[], datetime]

REJECTION_MESSAGES = {
    UploadRejection.TOO_LARGE: "This file exceeds the 20 MB limit.",
    UploadRejection.UNSUPPORTED_TYPE: (
        "This file type is not supported. Use .md, .txt, .pdf, or .docx."
    ),
    UploadRejection.IMAGE_ONLY: (
        "This PDF appears to be image-only or scanned and cannot be parsed."
    ),
    UploadRejection.EMPTY: "This file is empty.",
    UploadRejection.MISSING_DOCUMENT_TYPE: "Choose a document type before uploading.",
}


def utc_now() -> datetime:
    return datetime.now(tz=UTC)


@dataclass(frozen=True, slots=True)
class FileList:
    items: tuple[StoredFile, ...]
    total: int


@dataclass(frozen=True, slots=True)
class FileDetail:
    file: StoredFile
    chunks: tuple[EvidenceChunk, ...]


class FileLifecycleService:
    def __init__(
        self,
        *,
        files: SqliteFileRepository,
        storage: FileStorage,
        vectors: VectorIndex,
        audit: AuditRecorder,
        clock: Clock = utc_now,
    ) -> None:
        self._files = files
        self._storage = storage
        self._vectors = vectors
        self._audit = audit
        self._clock = clock

    def intake(
        self,
        actor: IdentityContext,
        *,
        file_name: str,
        content_type: str | None,
        payload: bytes,
        document_type: DocumentType | None,
        ip_address: str | None = None,
    ) -> Outcome[FileDetail]:
        del ip_address
        rejection = validate_upload(
            file_name=file_name,
            size=len(payload),
            content_type=content_type,
            payload=payload,
            document_type=document_type,
        )
        if rejection is not None:
            return Outcome.failure(
                OutcomeStatus.VALIDATION_FAILURE,
                REJECTION_MESSAGES[rejection],
                {"file": rejection.value},
            )
        assert document_type is not None
        now = self._clock()
        file_id = str(uuid.uuid4())
        storage_key = f"uploads/{actor.user_id}/{file_id}/{PurePosixPath(file_name).name}"
        stored = self._files.save(
            StoredFile(
                id=file_id,
                owner_id=actor.user_id,
                owner_email=actor.email,
                file_name=PurePosixPath(file_name).name,
                document_type=document_type,
                content_type=(content_type or "application/octet-stream").split(";")[0],
                size_bytes=len(payload),
                storage_key=storage_key,
                lifecycle=FileLifecycle.UPLOADING,
                created_at=now,
                uploaded_at=now,
            )
        )
        self._storage.write(storage_key, payload)
        return self._finish_pipeline(stored)

    def list_files(
        self,
        actor: IdentityContext,
        *,
        q: str | None = None,
        status: str | None = None,
        document_type: DocumentType | None = None,
        min_coverage: int | None = None,
        max_coverage: int | None = None,
    ) -> FileList:
        lifecycle: FileLifecycle | None = None
        not_analyzed = False
        include_deleted = False
        if status == "not_analyzed":
            not_analyzed = True
        elif status == "deleted":
            lifecycle = FileLifecycle.DELETED
            include_deleted = True
        elif status:
            lifecycle = FileLifecycle(status)
            include_deleted = lifecycle is FileLifecycle.DELETED
        items = self._files.list_files(
            FileQuery(
                owner_id=None if actor.is_admin else actor.user_id,
                q=q,
                lifecycle=lifecycle,
                not_analyzed=not_analyzed,
                document_type=document_type,
                min_coverage=min_coverage,
                max_coverage=max_coverage,
                include_deleted=include_deleted,
            )
        )
        return FileList(items=items, total=len(items))

    def get_file(self, actor: IdentityContext, file_id: str) -> Outcome[FileDetail]:
        stored = self._files.get(file_id)
        denied = self._deny_if_foreign(actor, stored)
        if denied is not None:
            return denied
        if stored is None:
            return Outcome.failure(OutcomeStatus.NO_RESULTS, "file not found")
        return Outcome.success(FileDetail(file=stored, chunks=self._files.chunks_for(file_id)))

    def cancel(self, actor: IdentityContext, file_id: str) -> Outcome[FileDetail]:
        stored = self._files.get(file_id)
        denied = self._deny_if_foreign(actor, stored)
        if denied is not None:
            return denied
        if stored is None:
            return Outcome.failure(OutcomeStatus.NO_RESULTS, "file not found")
        if stored.lifecycle in {FileLifecycle.READY, FileLifecycle.ERROR, FileLifecycle.DELETED}:
            return Outcome.failure(
                OutcomeStatus.VALIDATION_FAILURE,
                "This file can no longer be cancelled.",
                {"file": stored.lifecycle.value},
            )
        updated = self._files.save(
            replace(
                stored,
                cancelled=True,
                lifecycle=FileLifecycle.ERROR,
                error_message="Upload cancelled.",
            )
        )
        return Outcome.success(FileDetail(file=updated, chunks=()))

    def soft_delete(
        self,
        actor: IdentityContext,
        file_id: str,
        *,
        ip_address: str | None = None,
    ) -> Outcome[FileDetail]:
        stored = self._files.get(file_id)
        denied = self._deny_if_foreign(actor, stored)
        if denied is not None:
            return denied
        if stored is None:
            return Outcome.failure(OutcomeStatus.NO_RESULTS, "file not found")
        if stored.lifecycle is FileLifecycle.DELETED:
            return Outcome.failure(
                OutcomeStatus.VALIDATION_FAILURE, "This file is already deleted."
            )
        now = self._clock()
        updated = self._files.save(replace(stored, lifecycle=FileLifecycle.DELETED, deleted_at=now))
        self._audit.record(
            AuditEvent(
                occurred_at=now,
                event_type=AuditEventType.FILE_DELETED,
                result=AuditResult.SUCCESS,
                actor_email=actor.email,
                actor_id=actor.user_id,
                ip_address=ip_address,
                detail=file_id,
            )
        )
        return Outcome.success(FileDetail(file=updated, chunks=self._files.chunks_for(file_id)))

    def recover(
        self,
        actor: IdentityContext,
        file_id: str,
        *,
        ip_address: str | None = None,
        now: datetime | None = None,
    ) -> Outcome[FileDetail]:
        stored = self._files.get(file_id)
        denied = self._deny_if_foreign(actor, stored)
        if denied is not None:
            return denied
        if stored is None:
            return Outcome.failure(OutcomeStatus.NO_RESULTS, "file not found")
        moment = now or self._clock()
        if stored.lifecycle is not FileLifecycle.DELETED or not stored.is_recoverable(moment):
            return Outcome.failure(
                OutcomeStatus.VALIDATION_FAILURE,
                "This file can no longer be recovered.",
            )
        restored_lifecycle = FileLifecycle.READY if stored.indexed_at else FileLifecycle.ERROR
        updated = self._files.save(
            replace(stored, lifecycle=restored_lifecycle, deleted_at=None)
        )
        self._audit.record(
            AuditEvent(
                occurred_at=moment,
                event_type=AuditEventType.FILE_RECOVERED,
                result=AuditResult.SUCCESS,
                actor_email=actor.email,
                actor_id=actor.user_id,
                ip_address=ip_address,
                detail=file_id,
            )
        )
        return Outcome.success(FileDetail(file=updated, chunks=self._files.chunks_for(file_id)))

    def purge_expired(self, *, now: datetime | None = None) -> tuple[str, ...]:
        moment = now or self._clock()
        purged: list[str] = []
        for stored in self._files.list_deleted():
            if not stored.is_purge_eligible(moment):
                continue
            if self._storage.exists(stored.storage_key):
                self._storage.delete(stored.storage_key)
            self._vectors.delete_by_file(stored.id)
            self._files.delete_record(stored.id)
            self._audit.record(
                AuditEvent(
                    occurred_at=moment,
                    event_type=AuditEventType.FILE_PURGED,
                    result=AuditResult.SUCCESS,
                    actor_email=None,
                    actor_id=None,
                    ip_address=None,
                    detail=stored.id,
                )
            )
            purged.append(stored.id)
        return tuple(purged)

    def continue_processing(self, file_id: str) -> Outcome[FileDetail]:
        stored = self._files.get(file_id)
        if stored is None:
            return Outcome.failure(OutcomeStatus.NO_RESULTS, "file not found")
        if stored.lifecycle in {FileLifecycle.READY, FileLifecycle.ERROR, FileLifecycle.DELETED}:
            return Outcome.success(FileDetail(file=stored, chunks=self._files.chunks_for(file_id)))
        return self._finish_pipeline(stored)

    def _finish_pipeline(self, stored: StoredFile) -> Outcome[FileDetail]:
        current = self._files.get(stored.id) or stored
        if current.cancelled:
            return Outcome.success(self._mark_cancelled(current))

        now = self._clock()
        parsing = self._files.save(replace(current, lifecycle=FileLifecycle.PARSING))
        current = self._files.get(parsing.id) or parsing
        if current.cancelled:
            return Outcome.success(self._mark_cancelled(current))

        try:
            payload = self._storage.read(current.storage_key)
            text = parse_document(file_name=current.file_name, payload=payload)
        except (DocumentParseError, OSError) as error:
            failed = self._files.save(
                replace(
                    current,
                    lifecycle=FileLifecycle.ERROR,
                    error_message=str(error),
                )
            )
            return Outcome.failure(
                OutcomeStatus.PROCESSING_FAILURE,
                failed.error_message or "Unable to parse this file.",
                {"file": failed.id},
            )

        if not text.strip():
            message = REJECTION_MESSAGES[UploadRejection.IMAGE_ONLY]
            if extension_of(current.file_name) not in {".pdf"}:
                message = "This file did not contain extractable text."
            failed = self._files.save(
                replace(current, lifecycle=FileLifecycle.ERROR, error_message=message)
            )
            return Outcome.failure(
                OutcomeStatus.VALIDATION_FAILURE,
                message,
                {"file": UploadRejection.IMAGE_ONLY.value},
            )

        indexing = self._files.save(
            replace(current, lifecycle=FileLifecycle.INDEXING, parsed_at=now)
        )
        current = self._files.get(indexing.id) or indexing
        if current.cancelled:
            return Outcome.success(self._mark_cancelled(current))

        chunks = extract_fragments(
            file_id=current.id,
            source_file=current.file_name,
            text=text,
        )
        self._files.replace_chunks(current.id, chunks)
        self._vectors.upsert_chunks(chunks)
        covered = coverage_from_chunks(chunks)
        ready = self._files.save(
            replace(
                current,
                lifecycle=FileLifecycle.READY,
                coverage=FieldCoverage(covered),
                chunk_count=len(chunks),
                indexed_at=self._clock(),
                error_message=None,
            )
        )
        return Outcome.success(FileDetail(file=ready, chunks=chunks))

    def _mark_cancelled(self, stored: StoredFile) -> FileDetail:
        updated = self._files.save(
            replace(
                stored,
                cancelled=True,
                lifecycle=FileLifecycle.ERROR,
                error_message="Upload cancelled.",
            )
        )
        return FileDetail(file=updated, chunks=())

    def _deny_if_foreign(
        self, actor: IdentityContext, stored: StoredFile | None
    ) -> Outcome[FileDetail] | None:
        if stored is None:
            return None
        if actor.is_admin or actor.user_id == stored.owner_id:
            return None
        return Outcome.failure(
            OutcomeStatus.AUTHORIZATION_FAILURE,
            "You can only view or change your own files.",
            {"reason": "ownership_denied"},
        )
