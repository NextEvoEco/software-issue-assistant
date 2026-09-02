from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime

from app.persistence import SQLiteRepository
from app.retrieval import ChromaVectorStore
from audit.service import AUDIT_COLLECTION
from files.pipeline import FRAGMENTS_COLLECTION
from files.service import UPLOAD_QUEUE_COLLECTION

# Centralized retention lifecycle (CAS-CON-005): audit 90d, file recovery 30d, purge 90d.


@dataclass(frozen=True)
class RetentionSummary:
    audit_purged: int
    files_purged: int
    fragments_purged: int


class RetentionService:
    """Retention & purge lifecycle (t21).

    Represents retention as a centralized domain lifecycle job rather than ad hoc cleanup inside
    feature modules. Enforces the 90-day audit retention and purges deleted files (content + indexed
    fragments in SQLite and the vector store) once their 90-day purge marker has passed. Recovery
    within 30 days is owned by t14; this job only acts on already-expired markers.
    """

    def __init__(self, repository: SQLiteRepository, vector_store: ChromaVectorStore | None = None) -> None:
        self.repository = repository
        self.vector_store = vector_store

    def eligibility(self, now: datetime | None = None) -> dict:
        moment = now or datetime.now(UTC)
        audit_due = sum(1 for record in self.repository.list(AUDIT_COLLECTION) if self._expired(record.payload.get("retention_expires_at"), moment))
        files_due = sum(
            1
            for record in self.repository.list(UPLOAD_QUEUE_COLLECTION)
            if record.payload.get("deleted") and self._expired(record.payload.get("purge_after"), moment)
        )
        return {"audit_events_due": audit_due, "files_due": files_due}

    def purge(self, now: datetime | None = None) -> RetentionSummary:
        moment = now or datetime.now(UTC)

        audit_purged = 0
        for record in self.repository.list(AUDIT_COLLECTION):
            if self._expired(record.payload.get("retention_expires_at"), moment):
                self.repository.delete(AUDIT_COLLECTION, record.record_id)
                audit_purged += 1

        files_purged = 0
        fragments_purged = 0
        for record in self.repository.list(UPLOAD_QUEUE_COLLECTION):
            payload = record.payload
            if not payload.get("deleted") or not self._expired(payload.get("purge_after"), moment):
                continue
            for fragment in self.repository.list(FRAGMENTS_COLLECTION):
                if fragment.payload.get("source_file_id") != record.record_id:
                    continue
                if self.vector_store is not None:
                    self.vector_store.delete_document(fragment.payload["chunk_id"])
                self.repository.delete(FRAGMENTS_COLLECTION, fragment.record_id)
                fragments_purged += 1
            self.repository.delete(UPLOAD_QUEUE_COLLECTION, record.record_id)
            files_purged += 1

        return RetentionSummary(
            audit_purged=audit_purged,
            files_purged=files_purged,
            fragments_purged=fragments_purged,
        )

    @staticmethod
    def _expired(timestamp: str | None, moment: datetime) -> bool:
        if not timestamp:
            return False
        return moment > datetime.fromisoformat(timestamp)
