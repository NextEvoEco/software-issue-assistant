"""Deterministic AI self-assessment scoring from answer + feedback signals."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any

from app.models.feedback_enums import ASSESSMENT_DIMENSIONS


@dataclass(frozen=True)
class AssessmentInput:
    query: str
    answer_payload: dict[str, Any]
    rating: int
    tags: list[str]
    comment: str | None = None


@dataclass(frozen=True)
class AssessmentResult:
    overall: float
    relevance: float
    accuracy: float
    completeness: float
    traceability: float
    actionability: float
    notes: str

    def as_dict(self) -> dict[str, float | str]:
        return {
            "overall": self.overall,
            "relevance": self.relevance,
            "accuracy": self.accuracy,
            "completeness": self.completeness,
            "traceability": self.traceability,
            "actionability": self.actionability,
            "notes": self.notes,
        }


def _clamp(value: float) -> float:
    return round(max(0.0, min(1.0, value)), 3)


def _filled_field_ratio(payload: dict[str, Any]) -> float:
    tree = payload.get("tree") or []
    total = 0
    filled = 0
    for section in tree:
        for field in section.get("fields") or []:
            total += 1
            entries = field.get("entries") or []
            if entries and not field.get("empty", False):
                filled += 1
    if total == 0:
        return 0.2
    return filled / total


def _source_ratio(payload: dict[str, Any]) -> float:
    sources = payload.get("sources") or []
    if not sources:
        return 0.15
    cited = 0
    tree = payload.get("tree") or []
    for section in tree:
        for field in section.get("fields") or []:
            for entry in field.get("entries") or []:
                if entry.get("sourceIds") or entry.get("citations"):
                    cited += 1
    return _clamp(0.4 + min(len(sources), 5) * 0.1 + min(cited, 5) * 0.05)


def score_assessment(data: AssessmentInput) -> AssessmentResult:
    """Score without LLM calls — deterministic for tests and local baseline."""
    base = data.rating / 10.0
    tags = set(data.tags)
    filled = _filled_field_ratio(data.answer_payload)
    sources = _source_ratio(data.answer_payload)
    low_confidence = bool(data.answer_payload.get("lowConfidence"))

    relevance = base
    accuracy = base
    completeness = 0.35 * base + 0.65 * filled
    traceability = 0.25 * base + 0.75 * sources
    actionability = base * (0.85 if filled >= 0.5 else 0.65)

    if "irrelevant" in tags:
        relevance -= 0.35
    if "inaccurate" in tags:
        accuracy -= 0.35
    if "incomplete" in tags:
        completeness -= 0.25
    if "missing_evidence" in tags:
        traceability -= 0.3
    if "unclear" in tags:
        actionability -= 0.2
        relevance -= 0.1
    if "other" in tags and data.comment:
        actionability -= 0.05

    if low_confidence:
        accuracy -= 0.1
        relevance -= 0.05

    dims = {
        "relevance": _clamp(relevance),
        "accuracy": _clamp(accuracy),
        "completeness": _clamp(completeness),
        "traceability": _clamp(traceability),
        "actionability": _clamp(actionability),
    }
    overall = _clamp(sum(dims[name] for name in ASSESSMENT_DIMENSIONS) / len(ASSESSMENT_DIMENSIONS))

    notes_parts = [
        f"Overall quality estimated at {overall:.2f} from user rating {data.rating}/10."
    ]
    if tags:
        notes_parts.append(f"Feedback tags considered: {', '.join(sorted(tags))}.")
    if filled < 0.5:
        notes_parts.append("Trace fields are partially empty, lowering completeness.")
    if sources < 0.4:
        notes_parts.append("Limited citations reduce traceability.")
    if not tags and data.rating >= 8:
        notes_parts.append("Strong user rating with no negative tags.")

    notes = " ".join(notes_parts)
    return AssessmentResult(overall=overall, notes=notes, **dims)


def parse_answer_payload(response_json: str) -> dict[str, Any]:
    try:
        data = json.loads(response_json)
    except json.JSONDecodeError:
        return {}
    return data if isinstance(data, dict) else {}
