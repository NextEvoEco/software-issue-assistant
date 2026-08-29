"""File lifecycle, document types, and Problem Trace field coverage (`FR-FILES-*`)."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from enum import StrEnum


class DocumentType(StrEnum):
    TICKET = "ticket"
    LOG = "log"
    WIKI = "wiki"
    MEETING_NOTES = "meeting_notes"
    BUG_REPORT = "bug_report"
    CHANGELOG = "changelog"
    ISSUE = "issue"
    OTHER = "other"


class FileLifecycle(StrEnum):
    PENDING = "pending"
    UPLOADING = "uploading"
    PARSING = "parsing"
    INDEXING = "indexing"
    READY = "ready"
    ERROR = "error"
    DELETED = "deleted"


class FieldCategory(StrEnum):
    PROBLEM_PROFILE = "Problem Profile"
    CAUSE_AND_SCOPE = "Cause & Scope"
    RESOLUTION = "Resolution"


class UploadRejection(StrEnum):
    TOO_LARGE = "too_large"
    UNSUPPORTED_TYPE = "unsupported_type"
    IMAGE_ONLY = "image_only"
    EMPTY = "empty"
    MISSING_DOCUMENT_TYPE = "missing_document_type"


MAX_FILE_BYTES = 20 * 1024 * 1024
RECOVERY_DAYS = 30
PURGE_DAYS = 90

TRACE_FIELDS: tuple[tuple[str, FieldCategory], ...] = (
    ("problem_description", FieldCategory.PROBLEM_PROFILE),
    ("observed_symptoms", FieldCategory.PROBLEM_PROFILE),
    ("problem_determination_method", FieldCategory.PROBLEM_PROFILE),
    ("special_environment", FieldCategory.PROBLEM_PROFILE),
    ("dependencies", FieldCategory.PROBLEM_PROFILE),
    ("suspected_cause", FieldCategory.CAUSE_AND_SCOPE),
    ("confirmed_cause", FieldCategory.CAUSE_AND_SCOPE),
    ("affected_version", FieldCategory.CAUSE_AND_SCOPE),
    ("impact", FieldCategory.CAUSE_AND_SCOPE),
    ("missing_information", FieldCategory.CAUSE_AND_SCOPE),
    ("solution", FieldCategory.RESOLUTION),
    ("workaround", FieldCategory.RESOLUTION),
    ("verification", FieldCategory.RESOLUTION),
    ("fixed_version", FieldCategory.RESOLUTION),
    ("decision", FieldCategory.RESOLUTION),
)

TRACE_FIELD_IDS: tuple[str, ...] = tuple(field_id for field_id, _ in TRACE_FIELDS)

ALLOWED_EXTENSIONS = frozenset({".md", ".txt", ".pdf", ".docx"})
ALLOWED_CONTENT_TYPES = frozenset(
    {
        "text/markdown",
        "text/plain",
        "text/x-markdown",
        "application/pdf",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "application/octet-stream",
    }
)


@dataclass(frozen=True, slots=True)
class FieldCoverage:
    """Covered/missing state for the fixed 15 Problem Trace fields."""

    covered: tuple[str, ...] = ()

    @property
    def parsed_count(self) -> int:
        return len(self.covered)

    def is_covered(self, field_id: str) -> bool:
        return field_id in self.covered

    def as_rows(self) -> tuple[tuple[str, FieldCategory, bool], ...]:
        covered = set(self.covered)
        return tuple(
            (field_id, category, field_id in covered) for field_id, category in TRACE_FIELDS
        )


@dataclass(frozen=True, slots=True)
class EvidenceChunk:
    id: str
    file_id: str
    fields: tuple[str, ...]
    text: str
    source_file: str
    location: str
    vector_id: str | None = None


@dataclass(frozen=True, slots=True)
class StoredFile:
    id: str
    owner_id: str
    owner_email: str
    file_name: str
    document_type: DocumentType
    content_type: str
    size_bytes: int
    storage_key: str
    lifecycle: FileLifecycle
    coverage: FieldCoverage = field(default_factory=FieldCoverage)
    error_message: str | None = None
    chunk_count: int = 0
    created_at: datetime | None = None
    uploaded_at: datetime | None = None
    parsed_at: datetime | None = None
    indexed_at: datetime | None = None
    deleted_at: datetime | None = None
    cancelled: bool = False

    def recoverable_until(self) -> datetime | None:
        if self.deleted_at is None:
            return None
        return self.deleted_at + timedelta(days=RECOVERY_DAYS)

    def purge_eligible_at(self) -> datetime | None:
        if self.deleted_at is None:
            return None
        return self.deleted_at + timedelta(days=PURGE_DAYS)

    def is_recoverable(self, now: datetime) -> bool:
        deadline = self.recoverable_until()
        return deadline is not None and now < deadline

    def is_purge_eligible(self, now: datetime) -> bool:
        eligible = self.purge_eligible_at()
        return eligible is not None and now >= eligible


def extension_of(file_name: str) -> str:
    lowered = file_name.lower()
    if "." not in lowered:
        return ""
    return "." + lowered.rsplit(".", 1)[-1]


def validate_upload(
    *,
    file_name: str,
    size: int,
    content_type: str | None,
    payload: bytes,
    document_type: DocumentType | None,
) -> UploadRejection | None:
    if document_type is None:
        return UploadRejection.MISSING_DOCUMENT_TYPE
    if not payload or size <= 0:
        return UploadRejection.EMPTY
    if size > MAX_FILE_BYTES or len(payload) > MAX_FILE_BYTES:
        return UploadRejection.TOO_LARGE
    ext = extension_of(file_name)
    declared = (content_type or "").split(";")[0].strip().lower()
    if ext not in ALLOWED_EXTENSIONS:
        return UploadRejection.UNSUPPORTED_TYPE
    if declared and declared not in ALLOWED_CONTENT_TYPES:
        if ext in ALLOWED_EXTENSIONS:
            return None
        return UploadRejection.UNSUPPORTED_TYPE
    if ext == ".pdf" and not payload.lstrip().startswith(b"%PDF"):
        return UploadRejection.UNSUPPORTED_TYPE
    if ext == ".docx" and payload[:2] != b"PK":
        return UploadRejection.UNSUPPORTED_TYPE
    return None
