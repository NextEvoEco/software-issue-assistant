"""STS-TC-INT-005 - feedback, self-evaluation, and New Issue enrichment."""

from __future__ import annotations

from fastapi.testclient import TestClient

from app.core.config import Settings
from app.domain.files import TRACE_FIELD_IDS, DocumentType
from app.domain.identity import UserAccount
from app.persistence.audit_repository import SqliteAuditRecorder

from .conftest import USER_PASSWORD, auth_header, sign_in
from .test_file_intake import FULL_DOC, _actor, _service


def test_feedback_and_new_issue_are_persisted_and_searchable(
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

    submitted = client.post(
        "/api/feedback",
        headers=headers,
        json={
            "stars": 4.5,
            "tags": ["Helpful", "Traceable"],
            "comment": "Need the fixed version in the summary",
            "query": (
                "what is the evidence for problem_description and the solution"
            ),
            "answer_summary": "solution: evidence for solution",
            "field_ids": list(TRACE_FIELD_IDS),
        },
    )
    assert submitted.status_code == 200, submitted.text
    body = submitted.json()
    assert body["rating_10"] == 9.0
    assert body["self_eval_status"] == "completed"
    assert body["evaluation"]["traceability"] == 9

    analytics = client.get("/api/feedback/analytics", headers=headers)
    assert analytics.status_code == 200
    summary = analytics.json()
    assert summary["rated_count"] == 1
    assert summary["average_rating"] == 9.0
    assert summary["new_issues_created"] == 0
    assert summary["dimension_averages"]["relevance"] == 8.0

    created = client.post(
        "/api/feedback/issues",
        headers=headers,
        json={
            "query": "checkout 502 after failover",
            "answer_summary": "raise the pool",
            "linked_evidence": "ISS.md L1",
            "fields": {field_id: f"evidence for {field_id}" for field_id in TRACE_FIELD_IDS},
        },
    )
    assert created.status_code == 200, created.text
    issue = created.json()
    assert issue["id"].startswith("ISS-")
    assert issue["document_type"] == "issue"
    assert issue["covered_count"] == 15
    assert issue["status"] == "linked"
    assert issue["file_id"]
    assert "type" not in issue["fields"][0]
    assert {row["field_id"] for row in issue["fields"]} == set(TRACE_FIELD_IDS)

    history = client.get("/api/feedback/issues", headers=headers)
    assert history.status_code == 200
    listing = history.json()
    assert listing["open_count"] == 0
    assert listing["fields_captured"] == 15
    assert listing["items"][0]["id"] == issue["id"]

    filtered = client.get("/api/feedback/issues", headers=headers, params={"q": issue["id"]})
    assert filtered.json()["items"][0]["id"] == issue["id"]
