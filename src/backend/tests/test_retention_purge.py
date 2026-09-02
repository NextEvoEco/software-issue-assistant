import os
from datetime import UTC, datetime, timedelta

os.environ.setdefault("JWT_SECRET", "test-secret-value-with-32-characters")

from app.persistence import SQLiteDatabase, SQLiteRepository
from app.retrieval import ChromaVectorStore, InMemoryVectorBackend
from audit.service import AUDIT_COLLECTION
from files.pipeline import FRAGMENTS_COLLECTION
from files.service import UPLOAD_QUEUE_COLLECTION
from retention.service import RetentionService


def iso(days_from_now: int) -> str:
    return (datetime.now(UTC) + timedelta(days=days_from_now)).isoformat()


def make_service(tmp_path):
    repository = SQLiteRepository(SQLiteDatabase(tmp_path / "retention.db"))
    vector_store = ChromaVectorStore(backend=InMemoryVectorBackend())
    return repository, RetentionService(repository, vector_store=vector_store), vector_store


def test_expired_audit_events_are_purged_but_current_ones_kept(tmp_path):
    repository, service, _vs = make_service(tmp_path)
    repository.upsert(AUDIT_COLLECTION, "old", {"retention_expires_at": iso(-1), "timestamp": iso(-91)})
    repository.upsert(AUDIT_COLLECTION, "current", {"retention_expires_at": iso(10), "timestamp": iso(-1)})

    summary = service.purge()

    assert summary.audit_purged == 1
    assert repository.get(AUDIT_COLLECTION, "old") is None
    assert repository.get(AUDIT_COLLECTION, "current") is not None


def test_deleted_files_past_purge_marker_are_removed_with_fragments_and_vectors(tmp_path):
    repository, service, vector_store = make_service(tmp_path)
    from app.retrieval import SourceReference, VectorDocument

    # A deleted file whose 90-day purge marker has passed, with an indexed fragment.
    repository.upsert(
        UPLOAD_QUEUE_COLLECTION,
        "file-1",
        {"filename": "old.md", "size_bytes": 10, "document_type": "ticket", "stage": "ready", "progress": 100,
         "deleted": True, "purge_after": iso(-1)},
    )
    repository.upsert(
        FRAGMENTS_COLLECTION,
        "file-1:solution",
        {"source_file_id": "file-1", "chunk_id": "file-1:solution", "field_name": "solution", "text": "patch"},
    )
    vector_store.add_document(
        VectorDocument(
            document_id="file-1:solution",
            text="patch",
            embedding=[1.0, 0.0],
            source=SourceReference("file-1", "file-1:solution", "solution"),
        )
    )

    # A deleted file still inside the recovery window must NOT be purged.
    repository.upsert(
        UPLOAD_QUEUE_COLLECTION,
        "file-2",
        {"filename": "recent.md", "size_bytes": 10, "document_type": "ticket", "stage": "ready", "progress": 100,
         "deleted": True, "purge_after": iso(80)},
    )

    summary = service.purge()

    assert summary.files_purged == 1
    assert summary.fragments_purged == 1
    assert repository.get(UPLOAD_QUEUE_COLLECTION, "file-1") is None
    assert repository.get(FRAGMENTS_COLLECTION, "file-1:solution") is None
    assert vector_store.query([1.0, 0.0], limit=5) == []
    assert repository.get(UPLOAD_QUEUE_COLLECTION, "file-2") is not None


def test_eligibility_reports_counts_without_deleting(tmp_path):
    repository, service, _vs = make_service(tmp_path)
    repository.upsert(AUDIT_COLLECTION, "old", {"retention_expires_at": iso(-1), "timestamp": iso(-91)})
    repository.upsert(
        UPLOAD_QUEUE_COLLECTION,
        "file-1",
        {"filename": "x", "size_bytes": 1, "document_type": "ticket", "stage": "ready", "progress": 100,
         "deleted": True, "purge_after": iso(-1)},
    )

    eligibility = service.eligibility()

    assert eligibility["audit_events_due"] == 1
    assert eligibility["files_due"] == 1
    # Nothing deleted by eligibility check.
    assert repository.get(AUDIT_COLLECTION, "old") is not None
