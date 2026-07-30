"""Plain text and markdown parsers."""

from __future__ import annotations

from app.services.parsers.base import ParseResult, ParsedExcerpt


def parse_text(content: bytes) -> ParseResult:
    text = content.decode("utf-8")
    lines = [line for line in text.splitlines() if line.strip()]
    excerpts = [
        ParsedExcerpt(content=line, line=index + 1)
        for index, line in enumerate(lines[:20])
    ] or [ParsedExcerpt(content=text[:500], line=1)]
    return ParseResult(excerpts=excerpts)
