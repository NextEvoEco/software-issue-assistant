import os

from fastapi.testclient import TestClient

os.environ.setdefault("JWT_SECRET", "test-secret-value-with-32-characters")

from app.main import create_app
from app.persistence import SQLiteDatabase, SQLiteRepository
from auth import AuthenticationService, JWTService
from files import FileUploadService


class FakeConnection:
    def __init__(self, blocked: bool = False) -> None:
        self.blocked = blocked

    def blocking_status(self) -> dict:
        if self.blocked:
            return {"blocked": True, "reasons": ["No provider secret configured."], "contact_admin": "Contact admin."}
        return {"blocked": False, "reasons": [], "contact_admin": None}


def make_client(tmp_path, blocked: bool = False):
    repository = SQLiteRepository(SQLiteDatabase(tmp_path / "files.db"))
    auth_service = AuthenticationService(
        repository,
        JWTService("test-secret-value-with-32-characters", 60),
    )
    file_service = FileUploadService(repository, connection_service=FakeConnection(blocked))
    client = TestClient(create_app(auth_service=auth_service, file_service=file_service))
    return client, auth_service


def user_headers(client, auth_service):
    auth_service.create_user("user-1", "user@example.com", "password", role="user")
    token = client.post("/api/auth/login", json={"email": "user@example.com", "password": "password"}).json()["data"][
        "token"
    ]
    return {"Authorization": f"Bearer {token}"}


def test_user_uploads_supported_files_with_document_type_and_sees_queue(tmp_path):
    client, auth_service = make_client(tmp_path)
    headers = user_headers(client, auth_service)

    first = client.post(
        "/api/files/upload",
        json={"filename": "incident.md", "size_bytes": 2048, "document_type": "ticket"},
        headers=headers,
    )
    second = client.post(
        "/api/files/upload",
        json={"filename": "server-log.txt", "size_bytes": 4096, "document_type": "log"},
        headers=headers,
    )
    assert first.status_code == 200
    assert first.json()["data"]["item"]["stage"] == "uploading"
    assert first.json()["data"]["item"]["document_type"] == "ticket"

    queue = client.get("/api/files/queue", headers=headers).json()["data"]["items"]
    assert {item["filename"] for item in queue} == {"incident.md", "server-log.txt"}

    item_id = second.json()["data"]["item"]["item_id"]
    cancelled = client.post(f"/api/files/queue/{item_id}/cancel", headers=headers)
    assert cancelled.json()["data"]["item"]["stage"] == "cancelled"


def test_unsupported_format_and_oversize_are_rejected(tmp_path):
    client, auth_service = make_client(tmp_path)
    headers = user_headers(client, auth_service)

    unsupported = client.post(
        "/api/files/upload",
        json={"filename": "photo.png", "size_bytes": 1024, "document_type": "other"},
        headers=headers,
    )
    oversize = client.post(
        "/api/files/upload",
        json={"filename": "huge.pdf", "size_bytes": 21 * 1024 * 1024, "document_type": "other"},
        headers=headers,
    )

    assert unsupported.status_code == 422
    assert unsupported.json()["error"]["code"] == "unsupported_file"
    assert oversize.status_code == 422
    assert "20 MB" in oversize.json()["error"]["message"]


def test_upload_is_blocked_without_valid_llm_configuration(tmp_path):
    client, auth_service = make_client(tmp_path, blocked=True)
    headers = user_headers(client, auth_service)

    response = client.post(
        "/api/files/upload",
        json={"filename": "incident.md", "size_bytes": 2048, "document_type": "ticket"},
        headers=headers,
    )
    assert response.status_code == 409
    assert response.json()["error"]["code"] == "llm_unconfigured_blocked"
    assert response.json()["error"]["details"]["reasons"]
