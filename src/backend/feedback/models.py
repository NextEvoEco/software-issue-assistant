from __future__ import annotations

from dataclasses import dataclass, field

# Predefined quick feedback tags (FR-FEEDBACK-002).
QUICK_TAGS = {"relevant", "incomplete", "incorrect", "actionable", "unclear"}

FEEDBACK_COLLECTION = "feedback_records"
NEW_ISSUES_COLLECTION = "new_issues"

# AI self-evaluation dimensions, each scored 0-10 (FR-FEEDBACK-004).
SELF_EVAL_DIMENSIONS = ["relevance", "accuracy", "completeness", "traceability", "actionability"]

# A rating below this 10-point value counts as a low-scoring conversation.
LOW_SCORE_THRESHOLD = 6.0


@dataclass(frozen=True)
class FeedbackRecord:
    feedback_id: str
    answer_ref: str
    rating_stars: float
    rating_ten: float
    tags: list[str] = field(default_factory=list)
    comment: str | None = None
    self_eval: dict[str, int] | None = None
    created_at: str | None = None
