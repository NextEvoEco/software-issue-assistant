"""Enums for knowledge feedback domain."""

from __future__ import annotations

from enum import StrEnum


class AssessmentStatus(StrEnum):
    PENDING = "pending"
    RUNNING = "running"
    SUCCESS = "success"
    FAILURE = "failure"


class FeedbackTag(StrEnum):
    INCOMPLETE = "incomplete"
    INACCURATE = "inaccurate"
    IRRELEVANT = "irrelevant"
    MISSING_EVIDENCE = "missing_evidence"
    UNCLEAR = "unclear"
    OTHER = "other"


ALLOWED_FEEDBACK_TAGS = frozenset(tag.value for tag in FeedbackTag)

ASSESSMENT_DIMENSIONS = (
    "relevance",
    "accuracy",
    "completeness",
    "traceability",
    "actionability",
)

ISSUE_TYPES = frozenset({"bug", "question", "improvement", "documentation"})
ISSUE_SEVERITIES = frozenset({"low", "medium", "high", "critical"})
ISSUE_STATUSES = frozenset({"open", "investigating", "resolved"})
