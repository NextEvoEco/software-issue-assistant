"""Contract tests for conversation schemas."""

from __future__ import annotations

import pytest
from pydantic import TypeAdapter, ValidationError

from app.schemas.conversation import (
    TRACE_FIELD_ORDER,
    AnswerResponse,
    ClarifyingResponse,
    ConversationRequest,
    ConversationResponse,
    NoResultsResponse,
    ResponseType,
    TraceField,
    TraceSection,
    assert_no_g05_fields,
    empty_trace_tree,
)


adapter = TypeAdapter(ConversationResponse)


def test_clarifying_response_discriminator() -> None:
    payload = {
        "type": "clarifying",
        "questions": ["What error message do you see?"],
        "missingFields": ["observed_symptoms"],
    }
    result = adapter.validate_python(payload)
    assert isinstance(result, ClarifyingResponse)
    assert result.type == ResponseType.CLARIFYING


def test_no_results_response_discriminator() -> None:
    result = adapter.validate_python({"type": "no_results"})
    assert isinstance(result, NoResultsResponse)
    assert "upload_files" in result.actions


def test_answer_response_requires_fixed_tree_order() -> None:
    tree = empty_trace_tree()
    result = adapter.validate_python(
        {
            "type": "Software Issue Assistant",
            "lowConfidence": False,
            "tree": [section.model_dump() for section in tree],
            "overallConfidence": 0.8,
            "sources": [],
            "summary": {},
        }
    )
    assert isinstance(result, AnswerResponse)
    assert [section.id for section in result.tree] == [
        "RESOLUTION",
        "DETERMINATION · Problem",
        "DETERMINATION · Diagnosis",
    ]
    keys = [field.key for section in result.tree for field in section.fields]
    assert keys == list(TRACE_FIELD_ORDER)


def test_answer_rejects_wrong_field_order() -> None:
    with pytest.raises(ValidationError):
        TraceSection(
            id="RESOLUTION",
            fields=[
                TraceField(key="workaround", empty=True),
                TraceField(key="solution", empty=True),
                TraceField(key="verification", empty=True),
                TraceField(key="affected_version", empty=True),
                TraceField(key="fixed_version", empty=True),
            ],
        )


def test_low_confidence_is_backend_flag_on_answer() -> None:
    result = AnswerResponse(
        lowConfidence=True,
        tree=empty_trace_tree(),
        overallConfidence=0.2,
    )
    assert result.type == ResponseType.ANSWER
    assert result.lowConfidence is True


def test_g05_fields_are_forbidden() -> None:
    payload = {
        "type": "Software Issue Assistant",
        "lowConfidence": False,
        "tree": [section.model_dump() for section in empty_trace_tree()],
        "overallConfidence": 0.7,
        "assessment": {"overall": 0.9},
    }
    with pytest.raises(ValueError, match="Forbidden g05"):
        assert_no_g05_fields(payload)


def test_conversation_request_is_stateless_context() -> None:
    request = ConversationRequest(
        query="Login fails after upgrade",
        messages=[{"role": "user", "content": "Login fails after upgrade"}],
        conversationId="client-session-1",
    )
    dumped = request.model_dump()
    assert "historyId" not in dumped
    assert dumped["conversationId"] == "client-session-1"


def test_empty_fields_are_expressible() -> None:
    tree = empty_trace_tree()
    for section in tree:
        for field in section.fields:
            assert field.empty is True
            assert field.entries == []
