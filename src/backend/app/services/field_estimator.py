"""Deterministic field and segment estimation for local/testing use."""

from __future__ import annotations

from dataclasses import dataclass

from app.services.parsers.base import ParsedExcerpt

DOCUMENT_TYPES = ("ticket", "wiki", "bug", "meeting", "manual", "changelog", "log", "report")
FIELD_TYPES = (
    "problem_description",
    "solution",
    "affected_version",
    "root_cause",
    "workaround",
)


@dataclass(frozen=True)
class EstimatedSegment:
    content: str
    field_type: str
    page: int | None
    line: int | None


@dataclass(frozen=True)
class EstimationResult:
    document_type: str
    parsed_fields: list[str]
    segments: list[EstimatedSegment]


def estimate_fields(excerpts: list[ParsedExcerpt]) -> EstimationResult:
    joined = " ".join(excerpt.content.lower() for excerpt in excerpts)
    document_type = "ticket"
    if "wiki" in joined:
        document_type = "wiki"
    elif "bug" in joined or "error" in joined:
        document_type = "bug"
    elif "meeting" in joined:
        document_type = "meeting"

    segments: list[EstimatedSegment] = []
    for excerpt in excerpts[:5]:
        lowered = excerpt.content.lower()
        if "solution" in lowered or "fix" in lowered:
            field_type = "solution"
        elif "version" in lowered:
            field_type = "affected_version"
        else:
            field_type = "problem_description"
        segments.append(
            EstimatedSegment(
                content=excerpt.content,
                field_type=field_type,
                page=excerpt.page,
                line=excerpt.line,
            )
        )

    parsed_fields = sorted({segment.field_type for segment in segments})
    return EstimationResult(
        document_type=document_type,
        parsed_fields=parsed_fields,
        segments=segments,
    )
