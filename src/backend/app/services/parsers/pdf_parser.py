"""PDF parser using pypdf."""

from __future__ import annotations

import io

from pypdf import PdfReader

from app.services.parsers.base import ParseResult, ParsedExcerpt


def parse_pdf(content: bytes) -> ParseResult:
    reader = PdfReader(io.BytesIO(content))
    excerpts: list[ParsedExcerpt] = []
    for page_number, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").strip()
        if not text:
            continue
        for line_number, line in enumerate(text.splitlines(), start=1):
            cleaned = line.strip()
            if cleaned:
                excerpts.append(ParsedExcerpt(content=cleaned, page=page_number, line=line_number))
    if not excerpts:
        raise ValueError("PDF contains no extractable text")
    return ParseResult(excerpts=excerpts[:50])
