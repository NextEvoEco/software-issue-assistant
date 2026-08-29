"""Heuristic Problem Trace fragment extraction (`FR-FILES-006`).

Heading- and label-based mapping keeps extraction testable without an LLM.
The OpenAI adapter may later replace this at the composition root.
"""

from __future__ import annotations

import re
import uuid

from app.domain.files import TRACE_FIELD_IDS, EvidenceChunk

_HEADING = re.compile(r"^(#{1,6}|[-*])\s+(.+)$", re.MULTILINE)
_LABEL = re.compile(
    r"^(?P<field>" + "|".join(TRACE_FIELD_IDS) + r")\s*[:\-]\s*(?P<body>.+)$",
    re.IGNORECASE | re.MULTILINE,
)


def _normalize_heading(value: str) -> str | None:
    slug = re.sub(r"[^a-z0-9]+", "_", value.strip().lower()).strip("_")
    if slug in TRACE_FIELD_IDS:
        return slug
    aliases = {
        "problem": "problem_description",
        "symptoms": "observed_symptoms",
        "cause": "suspected_cause",
        "fix": "solution",
        "workaround": "workaround",
        "verification": "verification",
    }
    return aliases.get(slug)


def extract_fragments(*, file_id: str, source_file: str, text: str) -> tuple[EvidenceChunk, ...]:
    """Split document text into field-tagged chunks with stable source locations."""

    chunks: list[EvidenceChunk] = []
    current_field: str | None = None
    current_lines: list[str] = []
    current_line = 1
    start_line = 1

    def flush() -> None:
        nonlocal current_field, current_lines, start_line
        body = "\n".join(current_lines).strip()
        if current_field and body:
            chunk_id = str(
                uuid.uuid5(uuid.NAMESPACE_URL, f"{file_id}:{current_field}:{start_line}")
            )
            chunks.append(
                EvidenceChunk(
                    id=chunk_id,
                    file_id=file_id,
                    fields=(current_field,),
                    text=body,
                    source_file=source_file,
                    location=f"L{start_line}",
                    vector_id=chunk_id,
                )
            )
        current_field = None
        current_lines = []

    for index, raw in enumerate(text.splitlines(), start=1):
        heading = _HEADING.match(raw)
        label = _LABEL.match(raw)
        mapped = _normalize_heading(heading.group(2)) if heading else None
        if mapped:
            flush()
            current_field = mapped
            start_line = index
            current_line = index
            continue
        if label:
            flush()
            current_field = label.group("field").lower()
            start_line = index
            current_lines = [label.group("body").strip()]
            current_line = index
            continue
        if current_field:
            current_lines.append(raw)
            current_line = index

    flush()
    if not chunks and text.strip():
        chunk_id = str(uuid.uuid5(uuid.NAMESPACE_URL, f"{file_id}:unmapped:1"))
        chunks.append(
            EvidenceChunk(
                id=chunk_id,
                file_id=file_id,
                fields=(),
                text=text.strip(),
                source_file=source_file,
                location="L1",
                vector_id=chunk_id,
            )
        )
    _ = current_line
    return tuple(chunks)


def coverage_from_chunks(chunks: tuple[EvidenceChunk, ...]) -> tuple[str, ...]:
    ordered: list[str] = []
    seen: set[str] = set()
    for chunk in chunks:
        for field_id in chunk.fields:
            if field_id in TRACE_FIELD_IDS and field_id not in seen:
                seen.add(field_id)
                ordered.append(field_id)
    return tuple(ordered)
