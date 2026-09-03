import os

from fastapi.testclient import TestClient

os.environ.setdefault("JWT_SECRET", "test-secret-value-with-32-characters")

from app.main import create_app
from app.persistence import SQLiteDatabase, SQLiteRepository
from app.retrieval import ChromaVectorStore, InMemoryVectorBackend
from auth import AuthenticationService, JWTService
from feedback import NewIssueService


def make_client(tmp_path):
    repository = SQLiteRepository(SQLiteDatabase(tmp_path / "issues.db"))
    auth_service = AuthenticationService(
        repository,
        JWTService("test-secret-value-with-32-characters", 60),
    )
    # Share one vector store between enrichment (issue_service) and retrieval so an enriched issue
    # is retrievable; bind the issue service to the isolated per-test repository.
    vector_store = ChromaVectorStore(backend=InMemoryVectorBackend())
    issue_service = NewIssueService(repository, vector_store=vector_store)
    client = TestClient(
        create_app(auth_service=auth_service, issue_service=issue_service, vector_store=vector_store)
    )
    return client, auth_service


def user_headers(client, auth_service):
    auth_service.create_user("user-1", "user@example.com", "password", role="user")
    token = client.post("/api/auth/login", json={"email": "user@example.com", "password": "password"}).json()["data"][
        "token"
    ]
    return {"Authorization": f"Bearer {token}"}


def new_issue_payload():
    return {
        "source_query": "App crashes on startup when config missing",
        "related_answer": "answer-1",
        "evidence_refs": ["file-1:solution"],
        "fields": {
            "problem_description": "App crashes on startup",
            "solution": "Guard the missing config key before use",
            "affected_version": "2.3.1",
        },
    }


def test_new_issue_creation_confirms_id_and_uses_issue_document_type(tmp_path):
    client, auth_service = make_client(tmp_path)
    headers = user_headers(client, auth_service)

    response = client.post("/api/issues", json=new_issue_payload(), headers=headers)
    data = response.json()["data"]

    assert response.status_code == 200
    assert data["issue_id"]
    assert data["issue"]["document_type"] == "issue"
    # No type/severity/status/source required fields on the New Issue.
    assert "severity" not in data["issue"]
    assert "source" not in data["issue"]


def test_new_issue_rejects_unknown_fields(tmp_path):
    client, auth_service = make_client(tmp_path)
    headers = user_headers(client, auth_service)
    payload = new_issue_payload()
    payload["fields"]["made_up_field"] = "x"

    response = client.post("/api/issues", json=payload, headers=headers)
    assert response.status_code == 422


def test_new_issue_appears_in_feedback_history_with_summary_and_coverage(tmp_path):
    client, auth_service = make_client(tmp_path)
    headers = user_headers(client, auth_service)
    issue_id = client.post("/api/issues", json=new_issue_payload(), headers=headers).json()["data"]["issue_id"]

    listing = client.get("/api/issues", headers=headers).json()["data"]
    assert listing["open_count"] == 1
    assert listing["fields_captured"] == 3
    assert any(item["issue_id"] == issue_id for item in listing["issues"])

    detail = client.get(f"/api/issues/{issue_id}", headers=headers).json()["data"]
    assert detail["document_type"] == "issue"
    assert detail["coverage"]["total"] == 15
    assert detail["coverage"]["covered"] == 3

    filtered = client.get("/api/issues", params={"field": "solution"}, headers=headers).json()["data"]
    assert len(filtered["issues"]) == 1
    empty = client.get("/api/issues", params={"field": "workaround"}, headers=headers).json()["data"]
    assert empty["issues"] == []


def test_enriched_issue_becomes_retrievable_evidence(tmp_path):
    client, auth_service = make_client(tmp_path)
    headers = user_headers(client, auth_service)
    issue_id = client.post("/api/issues", json=new_issue_payload(), headers=headers).json()["data"]["issue_id"]

    enriched = client.post(f"/api/issues/{issue_id}/enrich", headers=headers).json()["data"]
    assert enriched["enriched"] is True
    assert enriched["indexed_fields"] == 3

    results = client.post(
        "/api/search/retrieve",
        json={"query": "Guard the missing config key before use"},
        headers=headers,
    ).json()["data"]["results"]
    assert any(chunk["source_file_id"] == issue_id for chunk in results)
