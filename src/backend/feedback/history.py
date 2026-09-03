from __future__ import annotations

from app.persistence import SQLiteRepository
from auth.models import AuthenticatedUser
from feedback.models import (
    FEEDBACK_COLLECTION,
    LOW_SCORE_THRESHOLD,
    NEW_ISSUES_COLLECTION,
    SELF_EVAL_DIMENSIONS,
)


class ChatHistoryService:
    """Chat History summaries (t19).

    Aggregates feedback records into the Chat History view: 10-point average answer rating, rated
    conversation count, low-scoring conversations, New Issues created, and AI self-evaluation
    dimension trends.
    """

    def __init__(self, repository: SQLiteRepository) -> None:
        self.repository = repository

    def summary(self, requester: AuthenticatedUser) -> dict:
        records = [record.payload for record in self.repository.list(FEEDBACK_COLLECTION)]
        rated_count = len(records)
        ratings = [record["rating_ten"] for record in records]
        average_rating_ten = round(sum(ratings) / rated_count, 1) if rated_count else 0.0
        low_scoring = sum(1 for value in ratings if value < LOW_SCORE_THRESHOLD)
        new_issues = len(self.repository.list(NEW_ISSUES_COLLECTION))

        trends: dict[str, float] = {}
        for dimension in SELF_EVAL_DIMENSIONS:
            scores = [
                record["self_eval"][dimension]
                for record in records
                if record.get("self_eval") and dimension in record["self_eval"]
            ]
            trends[dimension] = round(sum(scores) / len(scores), 1) if scores else 0.0

        return {
            "average_rating_ten": average_rating_ten,
            "rated_count": rated_count,
            "low_scoring_count": low_scoring,
            "new_issues_created": new_issues,
            "dimension_trends": trends,
            "records": sorted(records, key=lambda item: item.get("created_at") or "", reverse=True),
        }
