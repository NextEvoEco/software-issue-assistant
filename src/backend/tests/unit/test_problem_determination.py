"""Deterministic problem determination and clarification tests."""

from __future__ import annotations

import pytest

from app.schemas.conversation import ConversationRequest
from app.services.problem_determination import (
    build_clarification,
    determine_problem,
    evaluate_conversation_turn,
)


def test_incomplete_query_requests_clarification() -> None:
    request = ConversationRequest(query="Something is wrong")
    determination, clarifying = evaluate_conversation_turn(request)
    assert determination.sufficient is False
    assert clarifying is not None
    assert clarifying.type == "clarifying"
    assert clarifying.missingFields
    assert all("?" in question for question in clarifying.questions)


def test_complete_query_is_sufficient_for_retrieval() -> None:
    request = ConversationRequest(
        query=(
            "Login fails after upgrade to version 2.1.0. "
            "The UI shows HTTP 401 and stack trace in auth module logs."
        )
    )
    determination, clarifying = evaluate_conversation_turn(request)
    assert determination.sufficient is True
    assert clarifying is None
    assert "problem_description" in determination.filled_slots
    assert "observed_symptoms" in determination.filled_slots
    assert "affected_version" in determination.filled_slots


def test_multi_turn_context_fills_missing_slots() -> None:
    request = ConversationRequest(
        query="The error message is HTTP 500 timeout in payment service",
        messages=[
            {"role": "user", "content": "Checkout fails after deploy"},
            {
                "role": "assistant",
                "content": "Which version is affected and what symptom do you see?",
            },
            {"role": "user", "content": "Version 3.4.1"},
        ],
    )
    determination, clarifying = evaluate_conversation_turn(request)
    assert determination.sufficient is True
    assert clarifying is None


def test_clarification_targets_missing_fields_only() -> None:
    determination = determine_problem(ConversationRequest(query="App crash on startup"))
    clarifying = build_clarification(determination)
    assert "observed_symptoms" in clarifying.missingFields or "affected_version" in clarifying.missingFields
    # Do not ask for already filled problem_description when present.
    if "problem_description" in determination.filled_slots:
        assert "problem_description" not in clarifying.missingFields


def test_does_not_guess_unsupported_facts() -> None:
    determination = determine_problem(ConversationRequest(query="help"))
    assert "confirmed_cause" not in determination.filled_slots
    assert determination.sufficient is False


def test_service_does_not_persist_history(monkeypatch: pytest.MonkeyPatch) -> None:
    writes: list[object] = []

    def _forbidden_write(*_args, **_kwargs):  # noqa: ANN001
        writes.append(True)
        raise AssertionError("backend must not persist conversation history")

    monkeypatch.setattr("builtins.open", _forbidden_write)
    request = ConversationRequest(query="Login fails version 1.2 with HTTP 401")
    evaluate_conversation_turn(request)
    assert writes == []
