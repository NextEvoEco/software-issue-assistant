"""Unit tests for upload validation."""

from __future__ import annotations

import io
import zipfile

import pytest

from app.models.file_enums import FileType
from app.services.file_validation import (
    MAX_BATCH_FILES,
    MAX_UPLOAD_BYTES,
    detect_file_type,
    validate_batch,
)


def _zip_with(path: str, payload: bytes = b"x") -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        archive.writestr(path, payload)
    return buffer.getvalue()


def test_detect_pdf_from_content() -> None:
    assert detect_file_type("report.pdf", b"%PDF-1.4 sample") == FileType.PDF


def test_detect_docx_from_zip_signature() -> None:
    content = _zip_with("word/document.xml")
    assert detect_file_type("notes.docx", content, "application/zip") == FileType.DOCX


def test_reject_mismatched_extension_and_content() -> None:
    assert detect_file_type("fake.pdf", b"plain text", "application/pdf") is None


def test_validate_batch_rejects_oversized_file() -> None:
    _, errors = validate_batch([("big.txt", b"x" * (MAX_UPLOAD_BYTES + 1), "text/plain")])
    assert errors
    assert "maximum size" in errors[0].message.lower()


def test_validate_batch_rejects_too_many_files() -> None:
    items = [("a.txt", b"one", "text/plain") for _ in range(MAX_BATCH_FILES + 1)]
    _, errors = validate_batch(items)
    assert errors
    assert "maximum" in errors[0].message.lower()


def test_validate_batch_accepts_supported_text_file() -> None:
    validated, errors = validate_batch([("notes.md", b"# Title", "text/markdown")])
    assert not errors
    assert validated[0].file_type == FileType.MD
