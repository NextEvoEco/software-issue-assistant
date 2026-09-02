from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime, timedelta

from app.persistence import SQLiteRepository
from audit import AuditService
from files.pipeline import ProcessingService
from files.service import UPLOAD_QUEUE_COLLECTION
from auth.models import AuthenticatedUser

RECOVERY_WINDOW_DAYS = 30
PURGE_AFTER_DAYS = 90


class FileNotFoundError(ValueError):
    pass


@dataclass(frozen=True)
class FileSummary:
    item_id: str
    filename: str
    document_type: str
    size_bytes: int
    stage: str
    parsed_fields: int


class FileManagementService:
    """File list, detail, and soft deletion (t14).

    Presents the ready/processed files as a list, exposes a detail view (metadata + 15-field RAG
    coverage + processing timeline), and performs soft deletion with a 30-day recovery window and a
    90-day purge-eligibility marker. Delete events are recorded in the audit boundary (t06); the
    actual purge job is t21.
    """

    def __init__(
        self,
        repository: SQLiteRepository,
        processing_service: ProcessingService,
        audit_service: AuditService | None = None,
    ) -> None:
        self.repository = repository
        self.processing_service = processing_service
        self.audit_service = audit_service

    def list_files(
        self,
        requester: AuthenticatedUser,
        *,
        status: str | None = None,
        document_type: str | None = None,
        min_fields: int | None = None,
    ) -> list[FileSummary]:
        summaries = []
        for record in self.repository.list(UPLOAD_QUEUE_COLLECTION):
            payload = record.payload
            if payload.get("deleted"):
                continue
            summary = FileSummary(
                item_id=record.record_id,
                filename=payload["filename"],
                document_type=payload["document_type"],
                size_bytes=payload["size_bytes"],
                stage=payload["stage"],
                parsed_fields=payload.get("parsed_fields", 0),
            )
            if status and summary.stage != status:
                continue
            if document_type and summary.document_type != document_type:
                continue
            if min_fields is not None and summary.parsed_fields < min_fields:
                continue
            summaries.append(summary)
        return sorted(summaries, key=lambda item: item.filename)

    def file_detail(self, requester: AuthenticatedUser, item_id: str) -> dict:
        payload = self._require(item_id)
        coverage = self.processing_service.coverage_for(item_id)
        return {
            "item_id": item_id,
            "filename": payload["filename"],
            "document_type": payload["document_type"],
            "size_bytes": payload["size_bytes"],
            "stage": payload["stage"],
            "parsed_fields": payload.get("parsed_fields", 0),
            "coverage": {"total": coverage.total, "covered": coverage.covered, "categories": coverage.categories},
            "timeline": self._timeline(payload),
            "deleted": bool(payload.get("deleted")),
            "recovery_until": payload.get("recovery_until"),
            "purge_after": payload.get("purge_after"),
        }

    def soft_delete(self, requester: AuthenticatedUser, item_id: str) -> dict:
        payload = self._require(item_id)
        if payload.get("deleted"):
            raise FileNotFoundError("File is already deleted.")
        now = datetime.now(UTC)
        payload["deleted"] = True
        payload["deleted_at"] = now.isoformat()
        payload["recovery_until"] = (now + timedelta(days=RECOVERY_WINDOW_DAYS)).isoformat()
        payload["purge_after"] = (now + timedelta(days=PURGE_AFTER_DAYS)).isoformat()
        self.repository.upsert(UPLOAD_QUEUE_COLLECTION, item_id, payload)
        if self.audit_service is not None:
            self.audit_service.record_event(
                operation="file_delete",
                result="success",
                ip_address="internal",
                user_id=requester.user_id,
                user_email=requester.email,
            )
        return {"item_id": item_id, "deleted": True, "recovery_until": payload["recovery_until"]}

    def recover(self, requester: AuthenticatedUser, item_id: str) -> dict:
        payload = self._require(item_id)
        if not payload.get("deleted"):
            raise FileNotFoundError("File is not deleted.")
        recovery_until = payload.get("recovery_until")
        if recovery_until and datetime.now(UTC) > datetime.fromisoformat(recovery_until):
            raise FileNotFoundError("Recovery window has expired.")
        payload["deleted"] = False
        payload["deleted_at"] = None
        payload["recovery_until"] = None
        payload["purge_after"] = None
        self.repository.upsert(UPLOAD_QUEUE_COLLECTION, item_id, payload)
        return {"item_id": item_id, "deleted": False}

    def _require(self, item_id: str) -> dict:
        record = self.repository.get(UPLOAD_QUEUE_COLLECTION, item_id)
        if record is None:
            raise FileNotFoundError("File not found.")
        return dict(record.payload)

    @staticmethod
    def _timeline(payload: dict) -> list[dict]:
        timeline = [{"stage": "uploaded", "at": payload.get("created_at")}]
        timeline.append({"stage": payload["stage"], "at": payload.get("deleted_at") or payload.get("created_at")})
        return timeline
