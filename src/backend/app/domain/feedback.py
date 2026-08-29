"""Feedback records, rating conversion, and New Issue enrichment (`FR-FEEDBACK-*`)."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum

from app.domain.files import TRACE_FIELD_IDS, TRACE_FIELDS, FieldCategory

QUICK_TAGS: tuple[str, ...] = (
    "Helpful",
    "Answer accurate",
    "Needs more detail",
    "Sources insufficient",
    "Incomplete",
    "Traceable",
)

VALID_STARS: tuple[float, ...] = tuple(n / 2 for n in range(1, 11))
LOW_SCORE_THRESHOLD = 6.0
SELF_EVAL_DIMENSIONS: tuple[str, ...] = (
    "relevance",
    "accuracy",
    "completeness",
    "traceability",
    "actionability",
)


class SelfEvalStatus(StrEnum):
    COMPLETED = "completed"
    FAILED = "failed"


class IssueWorkflowStatus(StrEnum):
    OPEN = "open"
    TRIAGED = "triaged"
    LINKED = "linked"
    CLOSED = "closed"


@dataclass(frozen=True, slots=True)
class SelfEvaluation:
    relevance: int
    accuracy: int
    completeness: int
    traceability: int
    actionability: int

    def scores(self) -> dict[str, int]:
        return {
            "relevance": self.relevance,
            "accuracy": self.accuracy,
            "completeness": self.completeness,
            "traceability": self.traceability,
            "actionability": self.actionability,
        }


@dataclass(frozen=True, slots=True)
class FeedbackRecord:
    id: str
    created_at: datetime
    actor_id: str
    actor_email: str
    actor_name: str
    stars: float
    rating_10: float
    tags: tuple[str, ...]
    comment: str | None
    query: str
    answer_summary: str
    self_eval_status: SelfEvalStatus
    self_eval_error: str | None = None
    evaluation: SelfEvaluation | None = None


@dataclass(frozen=True, slots=True)
class IssueField:
    field_id: str
    category: FieldCategory
    value: str | None


@dataclass(frozen=True, slots=True)
class NewIssueRecord:
    id: str
    created_at: datetime
    actor_id: str
    actor_email: str
    actor_name: str
    query: str
    answer_summary: str
    linked_evidence: str
    fields: tuple[IssueField, ...]
    status: IssueWorkflowStatus
    file_id: str | None = None
    document_type: str = "issue"

    @property
    def covered_count(self) -> int:
        return sum(1 for item in self.fields if item.value and item.value.strip())

    @property
    def title(self) -> str:
        first = next(
            (
                item.value
                for item in self.fields
                if item.field_id == "problem_description" and item.value
            ),
            None,
        )
        return (first or self.query or self.id)[:80]


@dataclass(frozen=True, slots=True)
class ChatHistorySummary:
    average_rating: float
    rated_count: int
    low_score_count: int
    new_issues_created: int
    dimension_averages: dict[str, float]
    tag_counts: dict[str, int]
    weekly_trend: tuple[tuple[str, float], ...]
    items: tuple[FeedbackRecord, ...]


@dataclass(frozen=True, slots=True)
class IssueHistorySummary:
    created_by_me: int
    team_count: int
    open_count: int
    fields_captured: int
    items: tuple[NewIssueRecord, ...]


def stars_to_ten(stars: float) -> float:
    return round(stars * 2, 1)


def parse_stars(value: float) -> float | None:
    rounded = round(value * 2) / 2
    if rounded not in VALID_STARS:
        return None
    return rounded


def issue_fields_from_values(values: dict[str, str | None]) -> tuple[IssueField, ...]:
    return tuple(
        IssueField(field_id=field_id, category=category, value=_clean(values.get(field_id)))
        for field_id, category in TRACE_FIELDS
    )


def issue_markdown(record: NewIssueRecord) -> str:
    lines = [
        f"source_query: {record.query}",
        f"related_answer: {record.answer_summary}",
        f"linked_evidence: {record.linked_evidence}",
    ]
    for item in record.fields:
        lines.append(f"{item.field_id}: {item.value or ''}")
    return "\n".join(lines)


def _clean(value: str | None) -> str | None:
    if value is None:
        return None
    stripped = value.strip()
    return stripped or None


def empty_issue_fields() -> tuple[IssueField, ...]:
    return issue_fields_from_values({field_id: None for field_id in TRACE_FIELD_IDS})
