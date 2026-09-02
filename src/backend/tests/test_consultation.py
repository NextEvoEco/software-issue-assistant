import os

from fastapi.testclient import TestClient

os.environ.setdefault("JWT_SECRET", "test-secret-value-with-32-characters")

from app.main import create_app
from app.persistence import SQLiteDatabase, SQLiteRepository
from auth import AuthenticationService, JWTService
from search import ConsultationService


class FakeConnection:
    def __init__(self, blocked: bool = False) -> None:
        self.blocked = blocked

    def blocking_status(self) -> dict:
        if self.blocked:
            return {"blocked": True, "reasons": ["No provider secret configured."], "contact_admin": "Contact admin."}
        return {"blocked": False, "reasons": [], "contact_admin": None}


def make_client(tmp_path, blocked: bool = False):
    repository = SQLiteRepository(SQLiteDatabase(tmp_path / "search.db"))
    auth_service = AuthenticationService(
        repository,
        JWTService("test-secret-value-with-32-characters", 60),
    )
    consultation_service = ConsultationService(connection_service=FakeConnection(blocked))
    client = TestClient(create_app(auth_service=auth_service, consultation_service=consultation_service))
    return client, auth_service


def user_headers(client, auth_service):
    auth_service.create_user("user-1", "user@example.com", "password", role="user")
    token = client.post("/api/auth/login", json={"email": "user@example.com", "password": "password"}).json()["data"][
        "token"
    ]
    return {"Authorization": f"Bearer {token}"}


def test_thin_question_triggers_clarification(tmp_path):
    client, auth_service = make_client(tmp_path)
    headers = user_headers(client, auth_service)

    response = client.post(
        "/api/search/consult",
        json={"question": "app crashes", "conversation_context": ""},
        headers=headers,
    )
    data = response.json()["data"]
    assert data["status"] == "clarifying"
    assert len(data["clarification_questions"]) >= 1


def test_skip_clarification_proceeds_to_retrieval(tmp_path):
    client, auth_service = make_client(tmp_path)
    headers = user_headers(client, auth_service)

    response = client.post(
        "/api/search/consult",
        json={"question": "app crashes", "conversation_context": "", "skip_clarification": True},
        headers=headers,
    )
    assert response.json()["data"]["status"] == "ready_for_retrieval"


def test_clarification_answers_append_to_context_and_proceed(tmp_path):
    client, auth_service = make_client(tmp_path)
    headers = user_headers(client, auth_service)

    response = client.post(
        "/api/search/consult",
        json={
            "question": "app crashes",
            "conversation_context": "Reported by customer.",
            "clarification_answers": ["Windows 11, v2.3", "NullPointer on startup"],
        },
        headers=headers,
    )
    data = response.json()["data"]
    assert data["status"] == "ready_for_retrieval"
    assert "NullPointer on startup" in data["assembled_context"]
    assert "Reported by customer." in data["assembled_context"]


def test_search_is_blocked_without_valid_llm_configuration(tmp_path):
    client, auth_service = make_client(tmp_path, blocked=True)
    headers = user_headers(client, auth_service)

    response = client.post(
        "/api/search/consult",
        json={"question": "app crashes on startup with a null pointer", "conversation_context": "context"},
        headers=headers,
    )
    data = response.json()["data"]
    assert data["status"] == "blocked"
    assert data["reasons"]
    assert data["contact_admin"] is not None
