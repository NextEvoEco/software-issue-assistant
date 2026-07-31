"""Enumerations for uploaded file domain."""

from __future__ import annotations

from enum import StrEnum


class FileStage(StrEnum):
    UPLOAD = "upload"
    PARSING = "parsing"
    INDEXING = "indexing"
    READY = "ready"
    ERROR = "error"


class FileType(StrEnum):
    PDF = "PDF"
    DOCX = "DOCX"
    PPTX = "PPTX"
    XLSX = "XLSX"
    TXT = "TXT"
    MD = "MD"


SUPPORTED_FILE_TYPES = frozenset(FileType)
