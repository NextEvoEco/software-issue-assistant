import os

from fastapi.testclient import TestClient

os.environ.setdefault("JWT_SECRET", "test-secret-value-with-32-characters")

from app.main import create_app
from app.persistence import SQLiteDatabase, SQLiteRepository
from auth import AuthenticationService, JWTService
from files import FileUploadService, ProcessingService


class FakeConnection:
    def __init__(self, blocked: bool = False) -> None:
        self.blocked = blocked

    def blocking_status(self) -> dict:
        if self.blocked:
            return {"blocked": True, "reasons": ["No provider secret configured."], "contact_admin": "Contact admin."}
        return {"blocked": False, "reasons": [], "contact_admin": None}


def make_client(tmp_path, blocked: bool = False):
    repository = SQLiteRepository(SQLiteDatabase(tmp_path / "pipeline.db"))
    auth_service = AuthenticationService(
        repository,
        JWTService("test-secret-value-with-32-characters", 60),
    )
    connection = FakeConnection(blocked)
    file_service = FileUploadService(repository, connection_service=connection)
    processing_service = ProcessingService(repository, connection_service=connection)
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


def register(client, headers, filename="incident.md"):
    response = client.post(
        "/api/files/upload",
        json={"filename": filename, "size_bytes": 4096, "document_type": "ticket"},
        headers=headers,
    )
    return response.json()["data"]["item"]["item_id"]


SAMPLE = """Problem: App crashes on startup
Observed symptoms: NullPointerException in config loader
Affected version: 2.3.1
Solution: Guard the missing config key
Verification: Startup succeeds after patch
"""


def test_processing_reaches_ready_with_field_coverage(tmp_path):
    client, auth_service = make_client(tmp_path)
    headers = user_headers(client, auth_service)
    item_id = register(client, headers)

    response = client.post(f"/api/files/{item_id}/process", json={"content": SAMPLE}, headers=headers)
    data = response.json()["data"]

    assert response.status_code == 200
    assert data["total"] == 15
    assert data["covered"] == 5
    # Coverage is grouped into the three fixed categories.
    assert set(data["categories"]) == {"problem_profile", "cause_scope", "resolution"}
    assert data["categories"]["resolution"]["covered"] == 2  # solution + verification

    queue = client.get("/api/files/queue", headers=headers).json()["data"]["items"]
    item = next(entry for entry in queue if entry["item_id"] == item_id)
    assert item["stage"] == "ready"
    assert item["progress"] == 100


def test_coverage_endpoint_reports_covered_and_missing_fields(tmp_path):
    client, auth_service = make_client(tmp_path)
    headers = user_headers(client, auth_service)
    item_id = register(client, headers)
    client.post(f"/api/files/{item_id}/process", json={"content": SAMPLE}, headers=headers)

    coverage = client.get(f"/api/files/{item_id}/coverage", headers=headers).json()["data"]
    profile = coverage["categories"]["problem_profile"]["fields"]
    covered = {field["name"]: field["covered"] for field in profile}
    assert covered["problem_description"] is True
    assert covered["observed_symptoms"] is True
    assert covered["dependencies"] is False


def test_unsupported_or_empty_content_is_marked_error(tmp_path):
    client, auth_service = make_client(tmp_path)
    headers = user_headers(client, auth_service)
    item_id = register(client, headers)

    response = client.post(f"/api/files/{item_id}/process", json={"content": "   "}, headers=headers)
    assert response.status_code == 422
    assert response.json()["error"]["code"] == "unsupported_file"

    queue = client.get("/api/files/queue", headers=headers).json()["data"]["items"]
    item = next(entry for entry in queue if entry["item_id"] == item_id)
    assert item["stage"] == "error"


def test_processing_is_blocked_without_valid_llm_configuration(tmp_path):
    client, auth_service = make_client(tmp_path, blocked=True)
    headers = user_headers(client, auth_service)
    # Register while unblocked is impossible (upload also blocked); seed via direct service instead.
    # Here upload is blocked too, so assert the process path rejects a known id.
    response = client.post("/api/files/unknown/process", json={"content": SAMPLE}, headers=headers)
    assert response.status_code == 409
    assert response.json()["error"]["code"] == "llm_unconfigured_blocked"
