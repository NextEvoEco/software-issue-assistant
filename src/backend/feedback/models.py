from __future__ import annotations

from dataclasses import dataclass, field

# Predefined quick feedback tags (FR-FEEDBACK-002).
QUICK_TAGS = {"relevant", "incomplete", "incorrect", "actionable", "unclear"}

FEEDBACK_COLLECTION = "feedback_records"


@dataclass(frozen=True)
class FeedbackRecord:
    feedback_id: str
    answer_ref: str
    rating_stars: float
    rating_ten: float
    tags: list[str] = field(default_factory=list)
    comment: str | None = None
    created_at: str | None = None
