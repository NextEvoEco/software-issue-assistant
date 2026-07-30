"""Conversation request/response contracts for Issue Trace Search.

Backend is the sole authority for response type and confidence.
No rating, assessment, feedback, or issue-creation fields are allowed.
Conversation history is not persisted server-side.
"""

from __future__ import annotations

from enum import StrEnum
from typing import Annotated, Literal, Optional, Union

from pydantic import BaseModel, Field, field_validator


# Fixed Trace taxonomy — order is part of the contract.
RESOLUTION_FIELDS: tuple[str, ...] = (
    "solution",
    "workaround",
    "verification",
    "affected_version",
    "fixed_version",
)

PROBLEM_FIELDS: tuple[str, ...] = (
    "problem_description",
    "observed_symptoms",
    "special_environment",
    "dependencies",
)

DIAGNOSIS_FIELDS: tuple[str, ...] = (
    "problem_determination_method",
    "candidate_causes",
    "excluded_causes",
    "confirmed_cause",
)

TRACE_FIELD_ORDER: tuple[str, ...] = RESOLUTION_FIELDS + PROBLEM_FIELDS + DIAGNOSIS_FIELDS

SECTION_ORDER: tuple[str, ...] = (
    "RESOLUTION",
    "DETERMINATION · Problem",
    "DETERMINATION · Diagnosis",
)

SECTION_FIELDS: dict[str, tuple[str, ...]] = {
    "RESOLUTION": RESOLUTION_FIELDS,
    "DETERMINATION · Problem": PROBLEM_FIELDS,
    "DETERMINATION · Diagnosis": DIAGNOSIS_FIELDS,
}


class ResponseType(StrEnum):
    CLARIFYING = "clarifying"
    ANSWER = "Software Issue Assistant"
    NO_RESULTS = "no_results"


class StreamEventType(StrEnum):
    STATUS = "status"
    DELTA = "delta"
    RESULT = "result"
    ERROR = "error"
    CANCELLED = "cancelled"
    DONE = "done"


class ConversationRole(StrEnum):
    USER = "user"
    ASSISTANT = "assistant"


class EvidenceLocator(BaseModel):
    page: Optional[int] = None
    line: Optional[int] = None


class Citation(BaseModel):
    segmentId: str
    fileId: str
    fileName: str
    fieldType: str
    excerpt: str
    locator: EvidenceLocator = Field(default_factory=EvidenceLocator)
    confidence: float = Field(ge=0.0, le=1.0)
    similarity: float = Field(ge=0.0, le=1.0)


class SourceRef(BaseModel):
    fileId: str
    fileName: str
    mime: Optional[str] = None


class TraceEntry(BaseModel):
    value: str
    sourceFileName: str
    citation: Citation
    confidence: float = Field(ge=0.0, le=1.0)
    similarity: float = Field(ge=0.0, le=1.0)


class TraceField(BaseModel):
    key: str
    entries: list[TraceEntry] = Field(default_factory=list)
    empty: bool = True

    @field_validator("key")
    @classmethod
    def validate_key(cls, value: str) -> str:
        if value not in TRACE_FIELD_ORDER:
            raise ValueError(f"Unknown trace field: {value}")
        return value


class TraceSection(BaseModel):
    id: Literal["RESOLUTION", "DETERMINATION · Problem", "DETERMINATION · Diagnosis"]
    fields: list[TraceField]

    @field_validator("fields")
    @classmethod
    def validate_fields(cls, value: list[TraceField], info) -> list[TraceField]:
        section_id = info.data.get("id")
        expected = list(SECTION_FIELDS.get(section_id, ()))
        actual = [field.key for field in value]
        if actual != expected:
            raise ValueError(f"Field order for {section_id} must be {expected}, got {actual}")
        return value


class AnswerSummary(BaseModel):
    solution: Optional[str] = None
    affectedVersion: Optional[str] = None
    fixedVersion: Optional[str] = None


class ConversationMessage(BaseModel):
    role: ConversationRole
    content: str = Field(min_length=1, max_length=8000)


class ConversationRequest(BaseModel):
    """Stateless request: frontend sends current session context each turn."""

    query: str = Field(min_length=1, max_length=8000)
    messages: list[ConversationMessage] = Field(default_factory=list, max_length=40)
    conversationId: Optional[str] = Field(
        default=None,
        description="Client-side session id only; backend does not persist history",
    )


class ClarifyingResponse(BaseModel):
    type: Literal[ResponseType.CLARIFYING] = ResponseType.CLARIFYING
    questions: list[str] = Field(min_length=1, max_length=6)
    missingFields: list[str] = Field(default_factory=list)


class NoResultsResponse(BaseModel):
    type: Literal[ResponseType.NO_RESULTS] = ResponseType.NO_RESULTS
    message: str = "No matching evidence found in indexed files."
    actions: list[Literal["upload_files", "rephrase_query"]] = Field(
        default_factory=lambda: ["upload_files", "rephrase_query"]
    )


class AnswerResponse(BaseModel):
    type: Literal[ResponseType.ANSWER] = ResponseType.ANSWER
    lowConfidence: bool = False
    title: str = "Software Issue Assistant"
    summary: AnswerSummary = Field(default_factory=AnswerSummary)
    sources: list[SourceRef] = Field(default_factory=list)
    tree: list[TraceSection]
    overallConfidence: float = Field(ge=0.0, le=1.0)
    answerId: Optional[str] = Field(
        default=None,
        description="Persisted answer snapshot id for feedback/issue flows",
    )

    @field_validator("tree")
    @classmethod
    def validate_tree_order(cls, value: list[TraceSection]) -> list[TraceSection]:
        ids = [section.id for section in value]
        if ids != list(SECTION_ORDER):
            raise ValueError(f"Tree section order must be {list(SECTION_ORDER)}")
        return value


ConversationResponse = Annotated[
    Union[ClarifyingResponse, AnswerResponse, NoResultsResponse],
    Field(discriminator="type"),
]


class StreamEvent(BaseModel):
    event: StreamEventType
    message: Optional[str] = None
    result: Optional[ClarifyingResponse | AnswerResponse | NoResultsResponse] = None


FORBIDDEN_RESPONSE_KEYS = frozenset(
    {
        "assessment",
        "rating",
        "feedback",
        "score",
        "tags",
        "newIssue",
        "issue",
        "selfAssessment",
        "dimensions",
        "stars",
    }
)


def assert_no_g05_fields(payload: dict) -> None:
    """Raise if excluded g05 feedback/issue fields appear in a response dict."""
    stack = [payload]
    while stack:
        current = stack.pop()
        if isinstance(current, dict):
            for key, value in current.items():
                if key in FORBIDDEN_RESPONSE_KEYS:
                    raise ValueError(f"Forbidden g05 field present: {key}")
                stack.append(value)
        elif isinstance(current, list):
            stack.extend(current)


def empty_trace_tree() -> list[TraceSection]:
    """Build a complete empty Trace tree with placeholders for all 13 fields."""
    sections: list[TraceSection] = []
    for section_id in SECTION_ORDER:
        fields = [
            TraceField(key=key, entries=[], empty=True) for key in SECTION_FIELDS[section_id]
        ]
        sections.append(TraceSection(id=section_id, fields=fields))  # type: ignore[arg-type]
    return sections
