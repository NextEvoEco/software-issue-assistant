from __future__ import annotations

from typing import Protocol

from feedback.models import SELF_EVAL_DIMENSIONS


class SelfEvaluator(Protocol):
    def evaluate(self, answer_ref: str, rating_ten: float) -> dict[str, int]:
        """Return a 0-10 score for each self-evaluation dimension."""


class HeuristicSelfEvaluator:
    """Deterministic offline self-evaluator.

    The runtime AI adapter (t09) performs the real self-evaluation in production; this default
    derives stable per-dimension scores from the answer reference and the user rating so the
    behavior is testable without a provider. Scores are clamped to 0-10.
    """

    def evaluate(self, answer_ref: str, rating_ten: float) -> dict[str, int]:
        base = int(round(rating_ten))
        scores: dict[str, int] = {}
        for index, dimension in enumerate(SELF_EVAL_DIMENSIONS):
            offset = (sum(ord(char) for char in answer_ref) + index) % 3 - 1  # -1, 0, or +1
            scores[dimension] = max(0, min(10, base + offset))
        return scores
