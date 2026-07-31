"""Parser registry."""

from __future__ import annotations

from pathlib import Path

from app.models.file_enums import FileType
from app.services.parsers.base import ParseResult
from app.services.parsers.office_parser import parse_office
from app.services.parsers.pdf_parser import parse_pdf
from app.services.parsers.text_parser import parse_text


def parse_file(path: str, file_type: FileType) -> ParseResult:
    content = Path(path).read_bytes()
    if file_type in {FileType.TXT, FileType.MD}:
        return parse_text(content)
    if file_type == FileType.PDF:
        return parse_pdf(content)
    if file_type in {FileType.DOCX, FileType.PPTX, FileType.XLSX}:
        return parse_office(content, file_type)
    raise ValueError(f"No parser for file type: {file_type}")
