from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum


class ConsultationStatus(StrEnum):
    BLOCKED = "blocked"
    CLARIFYING = "clarifying"
    READY_FOR_RETRIEVAL = "ready_for_retrieval"


@dataclass(frozen=True)
class ConsultationOutcome:
    status: str
    clarification_questions: list[str] = field(default_factory=list)
    assembled_context: str = ""
    reasons: list[str] = field(default_factory=list)
    contact_admin: str | None = None
