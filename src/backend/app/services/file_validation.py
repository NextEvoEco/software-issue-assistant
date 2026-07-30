"""File upload validation constants and helpers."""

from __future__ import annotations

import io
import zipfile
from dataclasses import dataclass
from typing import Optional

from app.models.file_enums import FileType, SUPPORTED_FILE_TYPES

MAX_UPLOAD_BYTES = 20 * 1024 * 1024
MAX_BATCH_FILES = 5

_EXTENSION_TO_TYPE = {
    ".pdf": FileType.PDF,
    ".docx": FileType.DOCX,
    ".pptx": FileType.PPTX,
    ".xlsx": FileType.XLSX,
    ".txt": FileType.TXT,
    ".md": FileType.MD,
}

_MIME_TO_TYPE = {
    "application/pdf": FileType.PDF,
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document": FileType.DOCX,
    "application/vnd.openxmlformats-officedocument.presentationml.presentation": FileType.PPTX,
    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet": FileType.XLSX,
    "text/plain": FileType.TXT,
    "text/markdown": FileType.MD,
}


@dataclass(frozen=True)
class ValidatedUpload:
    filename: str
    content: bytes
    file_type: FileType
    mime: str


@dataclass(frozen=True)
class ValidationError:
    filename: str
    message: str


def extension_for_type(file_type: FileType) -> str:
    for ext, mapped in _EXTENSION_TO_TYPE.items():
        if mapped == file_type:
            return ext
    return ""


def detect_file_type(filename: str, content: bytes, declared_mime: Optional[str] = None) -> Optional[FileType]:
    """Detect supported file type from content; do not trust client MIME alone."""
    lower_name = filename.lower()
    ext_type = None
    for ext, file_type in _EXTENSION_TO_TYPE.items():
        if lower_name.endswith(ext):
            ext_type = file_type
            break

    if content.startswith(b"%PDF-"):
        return FileType.PDF

    if content.startswith(b"PK\x03\x04"):
        zip_type = _detect_office_zip_type(content)
        if zip_type is not None:
            return zip_type

    if _looks_like_text(content):
        if ext_type in {FileType.TXT, FileType.MD}:
            return ext_type

    return None


def resolve_mime(file_type: FileType) -> str:
    for mime, mapped in _MIME_TO_TYPE.items():
        if mapped == file_type:
            return mime
    return "application/octet-stream"


def validate_batch(
    items: list[tuple[str, bytes, Optional[str]]],
) -> tuple[list[ValidatedUpload], list[ValidationError]]:
    errors: list[ValidationError] = []
    if len(items) == 0:
        errors.append(ValidationError(filename="", message="At least one file is required"))
        return [], errors
    if len(items) > MAX_BATCH_FILES:
        errors.append(
            ValidationError(
                filename="",
                message=f"Maximum {MAX_BATCH_FILES} files allowed per upload",
            )
        )
        return [], errors

    validated: list[ValidatedUpload] = []
    for filename, content, declared_mime in items:
        safe_name = filename.split("\\")[-1].split("/")[-1] or "upload"
        if len(content) > MAX_UPLOAD_BYTES:
            errors.append(
                ValidationError(
                    filename=safe_name,
                    message=f"File exceeds maximum size of {MAX_UPLOAD_BYTES // (1024 * 1024)} MB",
                )
            )
            continue

        file_type = detect_file_type(safe_name, content, declared_mime)
        if file_type is None or file_type not in SUPPORTED_FILE_TYPES:
            errors.append(
                ValidationError(
                    filename=safe_name,
                    message="Unsupported file format. Allowed: PDF, DOCX, PPTX, XLSX, TXT, MD",
                )
            )
            continue

        validated.append(
            ValidatedUpload(
                filename=safe_name,
                content=content,
                file_type=file_type,
                mime=resolve_mime(file_type),
            )
        )

    if errors:
        return [], errors
    return validated, []


def _detect_office_zip_type(content: bytes) -> Optional[FileType]:
    try:
        with zipfile.ZipFile(io.BytesIO(content)) as archive:
            names = set(archive.namelist())
    except zipfile.BadZipFile:
        return None

    if "word/document.xml" in names:
        return FileType.DOCX
    if "ppt/presentation.xml" in names:
        return FileType.PPTX
    if "xl/workbook.xml" in names:
        return FileType.XLSX
    return None


def _looks_like_text(content: bytes) -> bool:
    if not content:
        return True
    try:
        content.decode("utf-8")
        return True
    except UnicodeDecodeError:
        try:
            content.decode("latin-1")
            return True
        except UnicodeDecodeError:
            return False
