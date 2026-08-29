"""STS-TC-UNIT-004 - file lifecycle, coverage, recoverability, and purge eligibility."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta

from app.domain.extraction import coverage_from_chunks, extract_fragments
from app.domain.files import (
    MAX_FILE_BYTES,
    TRACE_FIELD_IDS,
    DocumentType,
    FieldCoverage,
    FileLifecycle,
    StoredFile,
    UploadRejection,
    validate_upload,
)


def _file(**overrides: object) -> StoredFile:
    base = dict(
        id="file-1",
        owner_id="u1",
        owner_email="viewer.lee@example.com",
        file_name="ISS-1.md",
        document_type=DocumentType.ISSUE,
        content_type="text/markdown",
        size_bytes=12,
        storage_key="uploads/u1/file-1/ISS-1.md",
        lifecycle=FileLifecycle.PENDING,
        created_at=datetime(2026, 8, 1, tzinfo=UTC),
    )
    base.update(overrides)
    return StoredFile(**base)  # type: ignore[arg-type]


def test_validate_upload_requires_type_and_rejects_oversize_and_unsupported() -> None:
    payload = b"hello"
    assert (
        validate_upload(
            file_name="notes.md",
            size=len(payload),
            content_type="text/markdown",
            payload=payload,
            document_type=None,
        )
        is UploadRejection.MISSING_DOCUMENT_TYPE
    )
    assert (
        validate_upload(
            file_name="notes.md",
            size=MAX_FILE_BYTES + 1,
            content_type="text/markdown",
            payload=b"x" * (MAX_FILE_BYTES + 1),
            document_type=DocumentType.TICKET,
        )
        is UploadRejection.TOO_LARGE
    )
    assert (
        validate_upload(
            file_name="scan.png",
            size=4,
            content_type="image/png",
            payload=b"\x89PNG",
            document_type=DocumentType.OTHER,
        )
        is UploadRejection.UNSUPPORTED_TYPE
    )
    assert (
        validate_upload(
            file_name="notes.md",
            size=5,
            content_type="text/markdown",
            payload=b"hello",
            document_type=DocumentType.WIKI,
        )
        is None
    )


def test_lifecycle_and_coverage_states_keep_document_type_and_source() -> None:
    ready = _file(
        lifecycle=FileLifecycle.READY,
        coverage=FieldCoverage(("problem_description", "solution")),
        chunk_count=2,
    )
    assert ready.lifecycle is FileLifecycle.READY
    assert ready.document_type is DocumentType.ISSUE
    assert ready.coverage.parsed_count == 2
    rows = ready.coverage.as_rows()
    assert len(rows) == 15
    covered = {field_id: is_covered for field_id, _category, is_covered in rows}
    assert covered["problem_description"] is True
    assert covered["observed_symptoms"] is False
    categories = {category.value for _field_id, category, _covered in rows}
    assert categories == {"Problem Profile", "Cause & Scope", "Resolution"}


def test_recovery_window_and_purge_eligibility() -> None:
    deleted_at = datetime(2026, 1, 1, tzinfo=UTC)
    stored = _file(lifecycle=FileLifecycle.DELETED, deleted_at=deleted_at)
    assert stored.is_recoverable(deleted_at + timedelta(days=29)) is True
    assert stored.is_recoverable(deleted_at + timedelta(days=30)) is False
    assert stored.is_purge_eligible(deleted_at + timedelta(days=89)) is False
    assert stored.is_purge_eligible(deleted_at + timedelta(days=90)) is True


def test_extraction_keeps_source_file_and_location_references() -> None:
    text = "\n".join(f"{field_id}: evidence for {field_id}" for field_id in TRACE_FIELD_IDS)
    chunks = extract_fragments(file_id="f1", source_file="ISS-1.md", text=text)
    covered = coverage_from_chunks(chunks)
    assert covered == TRACE_FIELD_IDS
    assert all(chunk.source_file == "ISS-1.md" for chunk in chunks)
    assert all(chunk.location.startswith("L") for chunk in chunks)
    assert all(chunk.fields for chunk in chunks)
