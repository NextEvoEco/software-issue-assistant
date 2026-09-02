import os

from fastapi.testclient import TestClient

os.environ.setdefault("JWT_SECRET", "test-secret-value-with-32-characters")

from app.main import create_app
from app.persistence import SQLiteDatabase, SQLiteRepository
from auth import AuthenticationService, JWTService
from files import FileUploadService, ProcessingService


class Unblocked:
    def blocking_status(self) -> dict:
        return {"blocked": False, "reasons": [], "contact_admin": None}


def make_client(tmp_path):
    repository = SQLiteRepository(SQLiteDatabase(tmp_path / "retrieval.db"))
    auth_service = AuthenticationService(
        repository,
        JWTService("test-secret-value-with-32-characters", 60),
    )
    file_service = FileUploadService(repository, connection_service=Unblocked())
    processing_service = ProcessingService(repository, connection_service=Unblocked())
    # Shared vector store is created inside create_app and used by both processing and retrieval.
    client = TestClient(
        create_app(
            auth_service=auth_service,
            file_service=file_service,
            processing_service=processing_service,
        )
    )
    return client, auth_service


def user_headers(client, auth_service):
    auth_service.create_user("user-1", "user@example.com", "password", role="user")
    token = client.post("/api/auth/login", json={"email": "user@example.com", "password": "password"}).json()["data"][
        "token"
    ]
    return {"Authorization": f"Bearer {token}"}


def index_document(client, headers):
    item_id = client.post(
        "/api/files/upload",
        json={"filename": "incident.md", "size_bytes": 2048, "document_type": "ticket"},
        headers=headers,
    ).json()["data"]["item"]["item_id"]
    content = (
        "Problem: NullPointerException on startup when config missing\n"
        "Solution: Guard the missing configuration key before use\n"
        "Affected version: 2.3.1\n"
    )
    client.post(f"/api/files/{item_id}/process", json={"content": content}, headers=headers)
    return item_id


def test_retrieval_returns_ranked_chunks_with_source_and_similarity(tmp_path):
    client, auth_service = make_client(tmp_path)
    headers = user_headers(client, auth_service)
    item_id = index_document(client, headers)

    response = client.post(
        "/api/search/retrieve",
        json={"query": "NullPointerException on startup when config missing", "limit": 5},
        headers=headers,
    )
    results = response.json()["data"]["results"]

    assert response.status_code == 200
    assert len(results) >= 1
    top = results[0]
    assert top["source_file_id"] == item_id
    assert top["field_name"] in {"problem_description", "solution", "affected_version"}
    assert 0.0 <= top["similarity"] <= 1.0
    # Ranked descending by similarity.
    scores = [chunk["similarity"] for chunk in results]
    assert scores == sorted(scores, reverse=True)


def test_min_similarity_threshold_filters_results(tmp_path):
    client, auth_service = make_client(tmp_path)
    headers = user_headers(client, auth_service)
    index_document(client, headers)

    filtered = client.post(
        "/api/search/retrieve",
        json={"query": "NullPointerException on startup when config missing", "min_similarity": 1.01},
        headers=headers,
    ).json()["data"]["results"]
    assert filtered == []
