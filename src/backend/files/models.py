from __future__ import annotations

from dataclasses import dataclass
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


class UploadStage(StrEnum):
    PENDING = "pending"
    UPLOADING = "uploading"
    PARSING = "parsing"
    INDEXING = "indexing"
    READY = "ready"
    ERROR = "error"
    CANCELLED = "cancelled"


SUPPORTED_EXTENSIONS = {".md", ".txt", ".pdf", ".docx"}
MAX_FILE_SIZE_BYTES = 20 * 1024 * 1024  # 20 MB


@dataclass(frozen=True)
class QueueItem:
    item_id: str
    filename: str
    size_bytes: int
    document_type: str
    stage: str
    progress: int
    error: str | None = None
