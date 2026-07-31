"""Problem determination and clarification for Issue Trace queries.

Deterministic, provider-free heuristics decide whether the frontend session
context has enough problem-layer information to start retrieval.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from app.schemas.conversation import ConversationMessage, ConversationRequest, ClarifyingResponse

# Minimum problem-layer slots required before retrieval.
REQUIRED_SLOTS = (
    "problem_description",
    "observed_symptoms",
    "affected_version",
)

SLOT_HINTS: dict[str, tuple[str, ...]] = {
    "problem_description": (
        "fail",
        "error",
        "issue",
        "problem",
        "crash",
        "unable",
        "cannot",
        "can't",
        "broken",
        "login",
        "deploy",
        "timeout",
        "失敗",
        "錯誤",
        "無法",
    ),
    "observed_symptoms": (
        "symptom",
        "message",
        "stack",
        "exception",
        "trace",
        "returns",
        "shows",
        "log",
        "http",
        "500",
        "401",
        "403",
        "404",
        "症狀",
        "訊息",
    ),
    "affected_version": (
        "version",
        "v1",
        "v2",
        "upgrade",
        "release",
        "build",
        "版本",
        "升級",
    ),
    "special_environment": (
        "env",
        "environment",
        "prod",
        "production",
        "staging",
        "windows",
        "linux",
        "docker",
        "k8s",
        "環境",
    ),
    "dependencies": (
        "depend",
        "library",
        "package",
        "module",
        "service",
        "db",
        "database",
        "redis",
        "依賴",
        "模組",
    ),
}

CLARIFICATION_QUESTIONS: dict[str, str] = {
    "problem_description": "What problem are you trying to resolve?",
    "observed_symptoms": "What exact error message, symptom, or log output do you see?",
    "affected_version": "Which product or software version is affected?",
    "special_environment": "Which environment is impacted (for example production or staging)?",
    "dependencies": "Which module, service, or dependency is involved?",
}


@dataclass(frozen=True)
class ProblemDetermination:
    sufficient: bool
    filled_slots: dict[str, str] = field(default_factory=dict)
    missing_slots: tuple[str, ...] = ()
    query_text: str = ""


def _combined_text(request: ConversationRequest) -> str:
    parts = [request.query]
    for message in request.messages:
        if isinstance(message, ConversationMessage):
            parts.append(message.content)
        elif isinstance(message, dict):
            parts.append(str(message.get("content", "")))
    return "\n".join(parts).strip()


def _detect_slots(text: str) -> dict[str, str]:
    lowered = text.lower()
    filled: dict[str, str] = {}
    for slot, hints in SLOT_HINTS.items():
        if any(hint in lowered for hint in hints):
            # Capture a compact excerpt for downstream retrieval queries.
            filled[slot] = text[:500]
    # Version-like tokens without the word "version".
    if "affected_version" not in filled and re.search(r"\bv?\d+\.\d+(\.\d+)?\b", lowered):
        filled["affected_version"] = text[:500]
    return filled


def determine_problem(request: ConversationRequest) -> ProblemDetermination:
    query_text = _combined_text(request)
    filled = _detect_slots(query_text)
    missing = tuple(slot for slot in REQUIRED_SLOTS if slot not in filled)
    return ProblemDetermination(
        sufficient=len(missing) == 0,
        filled_slots=filled,
        missing_slots=missing,
        query_text=query_text,
    )


def build_clarification(determination: ProblemDetermination) -> ClarifyingResponse:
    questions: list[str] = []
    for slot in determination.missing_slots:
        question = CLARIFICATION_QUESTIONS.get(slot)
        if question and question not in questions:
            questions.append(question)
    if not questions:
        questions.append(CLARIFICATION_QUESTIONS["problem_description"])
    return ClarifyingResponse(
        questions=questions,
        missingFields=list(determination.missing_slots),
    )


def evaluate_conversation_turn(
    request: ConversationRequest,
) -> tuple[ProblemDetermination, ClarifyingResponse | None]:
    determination = determine_problem(request)
    if determination.sufficient:
        return determination, None
    return determination, build_clarification(determination)
