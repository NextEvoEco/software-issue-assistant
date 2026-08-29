"""STS-TC-INT-004 - consultation, retrieval, and answer assembly."""

from __future__ import annotations

from fastapi.testclient import TestClient

from app.api import dependencies
from app.core.config import Settings
from app.domain.consultation import AnswerState, ConversationMessage
from app.domain.files import DocumentType
from app.domain.identity import IdentityContext, UserAccount
from app.persistence.audit_repository import SqliteAuditRecorder

from .conftest import USER_PASSWORD, auth_header, sign_in
from .test_file_intake import FULL_DOC, _actor, _service

LONG_QUESTION = "what is the evidence for problem_description and the solution for this outage"


def test_consult_clarifies_then_answers_from_indexed_evidence(
    settings: Settings, audit: SqliteAuditRecorder, user_account: UserAccount
) -> None:
    files = _service(settings, audit)
    actor = _actor(user_account)
    uploaded = files.intake(
        actor,
        file_name="ISS-20260701-004.md",
        content_type="text/markdown",
        payload=FULL_DOC.encode("utf-8"),
        document_type=DocumentType.ISSUE,
    )
    assert uploaded.succeeded

    consult = dependencies.build_consultation_service(settings)
    clarifying = consult.consult(
        actor, messages=(ConversationMessage(role="user", content="help"),)
    )
    assert clarifying.value is not None
    assert clarifying.value.state is AnswerState.CLARIFYING
    assert clarifying.value.clarification is not None

    answered = consult.consult(
        actor,
        messages=(ConversationMessage(role="user", content=LONG_QUESTION),),
        skip_clarification=True,
    )
    assert answered.value is not None
    assert answered.value.state in {AnswerState.ANSWERING, AnswerState.LOW_CONFIDENCE}
    assert len(answered.value.fields) == 15
    assert any(item.covered and item.source_file for item in answered.value.fields)
    assert answered.value.chunks


def test_consult_reports_no_results_for_unrelated_questions(
    settings: Settings, user_account: UserAccount
) -> None:
    consult = dependencies.build_consultation_service(settings)
    outcome = consult.consult(
        IdentityContext(
            user_id=user_account.id,
            email=user_account.email,
            display_name=user_account.display_name,
            role=user_account.role,
        ),
        messages=(
            ConversationMessage(
                role="user",
                content="completely unrelated culinary recipe for sourdough bread",
            ),
        ),
        skip_clarification=True,
    )
    assert outcome.value is not None
    assert outcome.value.state is AnswerState.NO_RESULTS


def test_search_api_is_stateless(
    client: TestClient, user_account: UserAccount, settings: Settings, audit: SqliteAuditRecorder
) -> None:
    files = _service(settings, audit)
    files.intake(
        _actor(user_account),
        file_name="ISS.md",
        content_type="text/markdown",
        payload=FULL_DOC.encode("utf-8"),
        document_type=DocumentType.ISSUE,
    )
    token = sign_in(client, "viewer.lee@example.com", USER_PASSWORD)
    headers = auth_header(token)

    first = client.post(
        "/api/search",
        headers=headers,
        json={"messages": [{"role": "user", "content": "help"}]},
    )
    assert first.status_code == 200
    assert first.json()["state"] == "clarifying"
    assert first.json()["clarification"]["options"]

    second = client.post(
        "/api/search",
        headers=headers,
        json={
            "messages": [{"role": "user", "content": LONG_QUESTION}],
            "skip_clarification": True,
        },
    )
    assert second.status_code == 200
    body = second.json()
    assert body["state"] in {"answering", "low_confidence"}
    assert len(body["fields"]) == 15
    assert {row["category"] for row in body["fields"]} == {
        "Problem Profile",
        "Cause & Scope",
        "Resolution",
    }
