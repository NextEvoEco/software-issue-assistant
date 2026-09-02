from __future__ import annotations

import os
import uuid
from datetime import UTC, datetime

from app.persistence import SQLiteRepository
from auth.models import AuthenticatedUser
from files.models import (
    MAX_FILE_SIZE_BYTES,
    SUPPORTED_EXTENSIONS,
    DocumentType,
    QueueItem,
    UploadStage,
)
from llm.connection import LLMConnectionService

UPLOAD_QUEUE_COLLECTION = "upload_queue"


class UnsupportedFileError(ValueError):
    pass


class WorkflowBlockedError(RuntimeError):
    def __init__(self, reasons: list[str]) -> None:
        super().__init__("LLM-dependent workflow is blocked.")
        self.reasons = reasons


class FileUploadService:
    """Upload intake + queue (t12).

    Owns validation (format/size), document type, queue lifecycle state, and cancellation. The
    actual parsing/indexing pipeline is t13; this service registers uploads and honors the
    centralized LLM blocking determination (t10) before an upload may enter the pipeline.
    """

    def __init__(
        self,
        repository: SQLiteRepository,
        connection_service: LLMConnectionService | None = None,
    ) -> None:
        self.repository = repository
        self.connection_service = connection_service

    def register_upload(
        self,
        requester: AuthenticatedUser,
        *,
        filename: str,
        size_bytes: int,
        document_type: str,
    ) -> QueueItem:
        self._require_unblocked()
        self._validate_document_type(document_type)
        self._validate_file(filename, size_bytes)

        item = QueueItem(
            item_id=str(uuid.uuid4()),
            filename=filename,
            size_bytes=size_bytes,
            document_type=document_type,
            stage=UploadStage.UPLOADING.value,
            progress=0,
        )
        self._store(requester, item)
        return item

    def list_queue(self, requester: AuthenticatedUser) -> list[QueueItem]:
        items = []
        for record in self.repository.list(UPLOAD_QUEUE_COLLECTION):
            payload = record.payload
            items.append(
                QueueItem(
                    item_id=record.record_id,
                    filename=payload["filename"],
                    size_bytes=payload["size_bytes"],
                    document_type=payload["document_type"],
                    stage=payload["stage"],
                    progress=payload["progress"],
                    error=payload.get("error"),
                )
            )
        return sorted(items, key=lambda item: item.filename)

    def cancel(self, requester: AuthenticatedUser, item_id: str) -> QueueItem:
        record = self.repository.get(UPLOAD_QUEUE_COLLECTION, item_id)
        if record is None:
            raise ValueError("Queue item not found.")
        cancellable = {
            UploadStage.PENDING.value,
            UploadStage.UPLOADING.value,
            UploadStage.PARSING.value,
            UploadStage.INDEXING.value,
        }
        if record.payload["stage"] not in cancellable:
            raise ValueError("Only in-progress uploads can be cancelled.")
        payload = dict(record.payload)
        payload["stage"] = UploadStage.CANCELLED.value
        self.repository.upsert(UPLOAD_QUEUE_COLLECTION, item_id, payload)
        return QueueItem(
            item_id=item_id,
            filename=payload["filename"],
            size_bytes=payload["size_bytes"],
            document_type=payload["document_type"],
            stage=payload["stage"],
            progress=payload["progress"],
            error=payload.get("error"),
        )

    def _require_unblocked(self) -> None:
        if self.connection_service is None:
            return
        status = self.connection_service.blocking_status()
        if status["blocked"]:
            raise WorkflowBlockedError(status["reasons"])

    @staticmethod
    def _validate_document_type(document_type: str) -> None:
        if document_type not in {item.value for item in DocumentType}:
            raise UnsupportedFileError("Unsupported document type.")

    @staticmethod
    def _validate_file(filename: str, size_bytes: int) -> None:
        extension = os.path.splitext(filename)[1].lower()
        if extension not in SUPPORTED_EXTENSIONS:
            raise UnsupportedFileError(
                f"Unsupported file type '{extension or filename}'. Allowed: Markdown, TXT, PDF, DOCX."
            )
        if size_bytes > MAX_FILE_SIZE_BYTES:
            raise UnsupportedFileError("File exceeds the 20 MB size limit.")
        if size_bytes <= 0:
            raise UnsupportedFileError("File is empty.")

    def _store(self, requester: AuthenticatedUser, item: QueueItem) -> None:
        self.repository.upsert(
            UPLOAD_QUEUE_COLLECTION,
            item.item_id,
            {
                "filename": item.filename,
                "size_bytes": item.size_bytes,
                "document_type": item.document_type,
                "stage": item.stage,
                "progress": item.progress,
                "error": item.error,
                "uploader_id": requester.user_id,
                "created_at": datetime.now(UTC).isoformat(),
            },
        )
