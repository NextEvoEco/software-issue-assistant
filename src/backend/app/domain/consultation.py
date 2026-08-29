"""Problem Trace consultation records (`FR-SEARCH-*`).

The backend is stateless: every request carries the conversation the frontend holds.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from app.domain.files import TRACE_FIELDS, EvidenceChunk, FieldCategory


class AnswerState(StrEnum):
    CLARIFYING = "clarifying"
    ANSWERING = "answering"
    LOW_CONFIDENCE = "low_confidence"
    NO_RESULTS = "no_results"


LOW_SIMILARITY = 0.6
HIGH_SIMILARITY = 0.8
MIN_QUESTION_TOKENS = 6


@dataclass(frozen=True, slots=True)
class ConversationMessage:
    role: str
    content: str


@dataclass(frozen=True, slots=True)
class Clarification:
    prompt: str
    options: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class ScoredChunk:
    chunk: EvidenceChunk
    similarity: float


@dataclass(frozen=True, slots=True)
class FieldAnswer:
    field_id: str
    category: FieldCategory
    covered: bool
    value: str | None = None
    source_file: str | None = None
    location: str | None = None
    similarity: float | None = None


@dataclass(frozen=True, slots=True)
class TraceAnswer:
    state: AnswerState
    fields: tuple[FieldAnswer, ...]
    confidence: int
    avg_similarity: float
    summary: str
    chunks: tuple[ScoredChunk, ...] = ()
    clarification: Clarification | None = None

    @property
    def missing_ids(self) -> tuple[str, ...]:
        return tuple(item.field_id for item in self.fields if not item.covered)


def looks_incomplete(question: str) -> bool:
    tokens = [part for part in question.strip().split() if part]
    return len(tokens) < MIN_QUESTION_TOKENS


def default_clarification() -> Clarification:
    return Clarification(
        prompt="A bit more context will improve retrieval. What did you observe?",
        options=(
            "Timeouts or 5xx errors",
            "Crash or restart loop",
            "Slow responses",
            "Skip clarification",
        ),
    )


def token_similarity(query: str, text: str) -> float:
    query_tokens = {part.lower() for part in query.split() if part}
    text_tokens = {part.lower() for part in text.split() if part}
    if not query_tokens or not text_tokens:
        return 0.0
    return len(query_tokens & text_tokens) / len(query_tokens)


def confidence_percent(avg_similarity: float, result_count: int) -> int:
    weight = min(1.0, result_count / 5.0) if result_count else 0.0
    return max(0, min(100, int(round(avg_similarity * weight * 100))))


def assemble_answer(question: str, scored: tuple[ScoredChunk, ...]) -> TraceAnswer:
    if not scored:
        empty = tuple(
            FieldAnswer(field_id=field_id, category=category, covered=False)
            for field_id, category in TRACE_FIELDS
        )
        return TraceAnswer(
            state=AnswerState.NO_RESULTS,
            fields=empty,
            confidence=0,
            avg_similarity=0.0,
            summary="No relevant evidence was found in the indexed files.",
            chunks=(),
        )

    best: dict[str, FieldAnswer] = {}
    for item in scored:
        for field_id in item.chunk.fields:
            current = best.get(field_id)
            if current is None or (current.similarity or 0) < item.similarity:
                category = next(cat for fid, cat in TRACE_FIELDS if fid == field_id)
                best[field_id] = FieldAnswer(
                    field_id=field_id,
                    category=category,
                    covered=True,
                    value=item.chunk.text,
                    source_file=item.chunk.source_file,
                    location=item.chunk.location,
                    similarity=item.similarity,
                )

    fields = tuple(
        best.get(field_id)
        or FieldAnswer(field_id=field_id, category=category, covered=False)
        for field_id, category in TRACE_FIELDS
    )
    avg = sum(item.similarity for item in scored) / len(scored)
    confidence = confidence_percent(avg, len(scored))
    state = AnswerState.LOW_CONFIDENCE if avg < LOW_SIMILARITY else AnswerState.ANSWERING
    populated = [item for item in fields if item.covered]
    summary_bits = [
        f"{item.field_id}: {item.value}"
        for item in populated
        if item.field_id in {"solution", "affected_version", "fixed_version"} and item.value
    ]
    summary = (
        " ".join(summary_bits)
        if summary_bits
        else f"Retrieved {len(scored)} evidence chunks for {question[:80]}."
    )
    return TraceAnswer(
        state=state,
        fields=fields,
        confidence=confidence,
        avg_similarity=round(avg, 4),
        summary=summary,
        chunks=scored,
    )
