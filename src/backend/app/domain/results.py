"""Shared result envelope returned by application services.

``CAS-INT-001`` requires responses to distinguish success from the specific failure
kinds the UI has to render. Services return an :class:`Outcome`; the API layer maps it
to an HTTP response, so no layer below the API deals in HTTP semantics.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum


class OutcomeStatus(StrEnum):
    SUCCESS = "success"
    VALIDATION_FAILURE = "validation_failure"
    AUTHENTICATION_FAILURE = "authentication_failure"
    AUTHORIZATION_FAILURE = "authorization_failure"
    PROCESSING_FAILURE = "processing_failure"
    NO_RESULTS = "no_results"
    LOW_CONFIDENCE = "low_confidence"
    MAIL_FAILURE = "mail_failure"
    AI_UNAVAILABLE = "ai_unavailable"


@dataclass(frozen=True, slots=True)
class Outcome[T]:
    """A service result carrying either a value or an explicit failure status."""

    status: OutcomeStatus
    value: T | None = None
    message: str | None = None
    details: dict[str, str] = field(default_factory=dict)

    @property
    def succeeded(self) -> bool:
        return self.status is OutcomeStatus.SUCCESS

    @classmethod
    def success(cls, value: T) -> Outcome[T]:
        return cls(status=OutcomeStatus.SUCCESS, value=value)

    @classmethod
    def failure(
        cls,
        status: OutcomeStatus,
        message: str,
        details: dict[str, str] | None = None,
    ) -> Outcome[T]:
        if status is OutcomeStatus.SUCCESS:
            raise ValueError("failure() requires a non-success status")
        return cls(status=status, message=message, details=details or {})
