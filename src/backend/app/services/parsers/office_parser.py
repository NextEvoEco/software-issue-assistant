"""Office Open XML parsers for DOCX, PPTX, and XLSX."""

from __future__ import annotations

import io
import re
import zipfile
import xml.etree.ElementTree as ET

from app.models.file_enums import FileType
from app.services.parsers.base import ParseResult, ParsedExcerpt

_NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "main": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
}


def parse_office(content: bytes, file_type: FileType) -> ParseResult:
    if file_type == FileType.DOCX:
        return _parse_docx(content)
    if file_type == FileType.PPTX:
        return _parse_pptx(content)
    if file_type == FileType.XLSX:
        return _parse_xlsx(content)
    raise ValueError(f"Unsupported office type: {file_type}")


def _parse_docx(content: bytes) -> ParseResult:
    with zipfile.ZipFile(io.BytesIO(content)) as archive:
        xml = archive.read("word/document.xml")
    root = ET.fromstring(xml)
    lines = [
        node.text.strip()
        for node in root.findall(".//w:t", _NS)
        if node.text and node.text.strip()
    ]
    excerpts = [ParsedExcerpt(content=line, line=index + 1) for index, line in enumerate(lines[:50])]
    if not excerpts:
        raise ValueError("DOCX contains no extractable text")
    return ParseResult(excerpts=excerpts)


def _parse_pptx(content: bytes) -> ParseResult:
    with zipfile.ZipFile(io.BytesIO(content)) as archive:
        slide_names = sorted(
            name for name in archive.namelist() if re.match(r"ppt/slides/slide\d+\.xml", name)
        )
        excerpts: list[ParsedExcerpt] = []
        for page_number, slide_name in enumerate(slide_names, start=1):
            root = ET.fromstring(archive.read(slide_name))
            for node in root.findall(".//a:t", _NS):
                if node.text and node.text.strip():
                    excerpts.append(ParsedExcerpt(content=node.text.strip(), page=page_number))
    if not excerpts:
        raise ValueError("PPTX contains no extractable text")
    return ParseResult(excerpts=excerpts[:50])


def _parse_xlsx(content: bytes) -> ParseResult:
    with zipfile.ZipFile(io.BytesIO(content)) as archive:
        shared_root = ET.fromstring(archive.read("xl/sharedStrings.xml"))
        strings = []
        for item in shared_root.findall(".//main:si", _NS):
            text = "".join(node.text or "" for node in item.findall(".//main:t", _NS)).strip()
            if text:
                strings.append(text)
    excerpts = [ParsedExcerpt(content=value, line=index + 1) for index, value in enumerate(strings[:50])]
    if not excerpts:
        raise ValueError("XLSX contains no extractable text")
    return ParseResult(excerpts=excerpts)
