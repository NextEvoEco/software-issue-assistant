from __future__ import annotations

import uuid
from datetime import UTC, datetime

from app.persistence import SQLiteRepository
from auth.models import AuthenticatedUser
from feedback.evaluation import SelfEvaluator
from feedback.models import FEEDBACK_COLLECTION, QUICK_TAGS, FeedbackRecord


class FeedbackService:
    """Answer rating, tags, comments (t18) and AI self-evaluation trigger (t19).

    Captures the base feedback input for a Problem Trace answer: a 5-star (half-star) rating
    converted to a 10-point internal scale, optional quick tags, and an optional free-text comment.
    Submission requires a rating. When a self-evaluator is provided (t19), submission also triggers
    an AI self-evaluation whose 0-10 dimension scores are stored on the feedback record.
    """

    def __init__(self, repository: SQLiteRepository, self_evaluator: SelfEvaluator | None = None) -> None:
        self.repository = repository
        self.self_evaluator = self_evaluator

    def submit(
        self,
        requester: AuthenticatedUser,
        *,
        answer_ref: str,
        rating_stars: float | None,
        tags: list[str] | None = None,
        comment: str | None = None,
    ) -> FeedbackRecord:
        rating = self._validate_rating(rating_stars)
        selected_tags = self._validate_tags(tags or [])
        rating_ten = rating * 2

        # Feedback submission triggers AI self-evaluation when an evaluator is configured (t19).
        self_eval = self.self_evaluator.evaluate(answer_ref, rating_ten) if self.self_evaluator else None

        record = FeedbackRecord(
            feedback_id=str(uuid.uuid4()),
            answer_ref=answer_ref,
            rating_stars=rating,
            rating_ten=rating_ten,
            tags=selected_tags,
            comment=(comment or "").strip() or None,
            self_eval=self_eval,
            created_at=datetime.now(UTC).isoformat(),
        )
        self.repository.upsert(
            FEEDBACK_COLLECTION,
            record.feedback_id,
            {
                "answer_ref": record.answer_ref,
                "rating_stars": record.rating_stars,
                "rating_ten": record.rating_ten,
                "tags": record.tags,
                "comment": record.comment,
                "self_eval": record.self_eval,
                "user_id": requester.user_id,
                "created_at": record.created_at,
            },
        )
        return record

    @staticmethod
    def _validate_rating(rating_stars: float | None) -> float:
        if rating_stars is None:
            raise ValueError("A rating is required before submitting feedback.")
        # 5-star scale with half-star granularity.
        valid = {value / 2 for value in range(1, 11)}  # 0.5 .. 5.0
        if rating_stars not in valid:
            raise ValueError("Rating must be between 0.5 and 5 stars in half-star steps.")
        return float(rating_stars)

    @staticmethod
    def _validate_tags(tags: list[str]) -> list[str]:
        unknown = [tag for tag in tags if tag not in QUICK_TAGS]
        if unknown:
            raise ValueError(f"Unknown feedback tags: {', '.join(unknown)}.")
        # De-duplicate while preserving order.
        seen: list[str] = []
        for tag in tags:
            if tag not in seen:
                seen.append(tag)
        return seen
