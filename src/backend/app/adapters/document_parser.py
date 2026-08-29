"""Turn uploaded bytes into extractable text. Binary formats stay in this adapter."""

from __future__ import annotations

import re
import zipfile
from io import BytesIO
from xml.etree import ElementTree

from app.domain.files import extension_of

_PDF_Tj = re.compile(rb"\((?:\\.|[^\\)])*\)\s*Tj")
_NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


class DocumentParseError(Exception):
    """Raised when a supported container cannot yield usable text."""


def parse_document(*, file_name: str, payload: bytes) -> str:
    ext = extension_of(file_name)
    if ext in {".md", ".txt"}:
        return payload.decode("utf-8", errors="replace")
    if ext == ".pdf":
        return _pdf_text(payload)
    if ext == ".docx":
        return _docx_text(payload)
    raise DocumentParseError(f"unsupported extension: {ext}")


def _pdf_text(payload: bytes) -> str:
    snippets: list[str] = []
    for match in _PDF_Tj.finditer(payload):
        raw = match.group(0)
        inner = raw[1 : raw.rfind(b")")]
        snippets.append(inner.decode("latin-1", errors="replace").replace("\\n", "\n"))
    return "\n".join(part.strip() for part in snippets if part.strip())


def _docx_text(payload: bytes) -> str:
    try:
        with zipfile.ZipFile(BytesIO(payload)) as archive:
            xml = archive.read("word/document.xml")
    except (KeyError, zipfile.BadZipFile) as error:
        raise DocumentParseError("not a valid DOCX document") from error
    root = ElementTree.fromstring(xml)
    paragraphs = [
        "".join(node.text or "" for node in paragraph.findall(".//w:t", _NS)).strip()
        for paragraph in root.findall(".//w:p", _NS)
    ]
    return "\n".join(part for part in paragraphs if part)
