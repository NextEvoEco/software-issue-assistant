"""Parser result types."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class ParsedExcerpt:
    content: str
    page: Optional[int] = None
    line: Optional[int] = None


@dataclass(frozen=True)
class ParseResult:
    excerpts: list[ParsedExcerpt]
