import os

from fastapi.testclient import TestClient

os.environ.setdefault("JWT_SECRET", "test-secret-value-with-32-characters")

from app.main import create_app
from app.persistence import SQLiteDatabase, SQLiteRepository
from audit import AuditService
from auth import AuthenticationService, JWTService
from auth.models import AccountStatus, AuthenticatedUser
from files import FileManagementService, FileUploadService, ProcessingService


class Unblocked:
    def blocking_status(self) -> dict:
        return {"blocked": False, "reasons": [], "contact_admin": None}


def make_client(tmp_path):
    repository = SQLiteRepository(SQLiteDatabase(tmp_path / "mgmt.db"))
    auth_service = AuthenticationService(
        repository,
        JWTService("test-secret-value-with-32-characters", 60),
    )
    audit_service = AuditService(repository)
    file_service = FileUploadService(repository, connection_service=Unblocked())
    processing_service = ProcessingService(repository, connection_service=Unblocked())
    management_service = FileManagementService(repository, processing_service, audit_service=audit_service)
    client = TestClient(
        create_app(
            auth_service=auth_service,
            audit_service=audit_service,
            file_service=file_service,
            processing_service=processing_service,
            management_service=management_service,
        )
    )
    return client, auth_service, audit_service


SAMPLE = "Problem: crash\nSolution: patch\nAffected version: 2.3\n"


def user_headers(client, auth_service):
    auth_service.create_user("user-1", "user@example.com", "password", role="user")
    token = client.post("/api/auth/login", json={"email": "user@example.com", "password": "password"}).json()["data"][
        "token"
    ]
    return {"Authorization": f"Bearer {token}"}


def upload_and_process(client, headers, filename, document_type="ticket"):
    item_id = client.post(
        "/api/files/upload",
        json={"filename": filename, "size_bytes": 2048, "document_type": document_type},
        headers=headers,
    ).json()["data"]["item"]["item_id"]
    client.post(f"/api/files/{item_id}/process", json={"content": SAMPLE}, headers=headers)
    return item_id


def test_file_list_shows_metadata_and_supports_filters(tmp_path):
    client, auth_service, _audit = make_client(tmp_path)
    headers = user_headers(client, auth_service)
    upload_and_process(client, headers, "incident.md", "ticket")
    upload_and_process(client, headers, "notes.txt", "wiki")

    listing = client.get("/api/files/list", headers=headers).json()["data"]["files"]
    assert {item["filename"] for item in listing} == {"incident.md", "notes.txt"}
    assert all(item["parsed_fields"] == 3 for item in listing)

    filtered = client.get("/api/files/list", params={"document_type": "wiki"}, headers=headers).json()["data"]["files"]
    assert [item["filename"] for item in filtered] == ["notes.txt"]

    by_stage = client.get("/api/files/list", params={"status": "ready"}, headers=headers).json()["data"]["files"]
    assert len(by_stage) == 2


def test_file_detail_reports_coverage_and_timeline(tmp_path):
    client, auth_service, _audit = make_client(tmp_path)
    headers = user_headers(client, auth_service)
    item_id = upload_and_process(client, headers, "incident.md")

    detail = client.get(f"/api/files/{item_id}/detail", headers=headers).json()["data"]
    assert detail["coverage"]["total"] == 15
    assert detail["coverage"]["covered"] == 3
    assert set(detail["coverage"]["categories"]) == {"problem_profile", "cause_scope", "resolution"}
    assert len(detail["timeline"]) >= 1


def test_soft_delete_sets_recovery_window_audits_and_hides_from_list(tmp_path):
    client, auth_service, audit_service = make_client(tmp_path)
    headers = user_headers(client, auth_service)
    item_id = upload_and_process(client, headers, "incident.md")

    deleted = client.post(f"/api/files/{item_id}/delete", headers=headers).json()["data"]
    assert deleted["deleted"] is True
    assert deleted["recovery_until"] is not None

    listing = client.get("/api/files/list", headers=headers).json()["data"]["files"]
    assert all(item["item_id"] != item_id for item in listing)

    admin = AuthenticatedUser(user_id="a", email="a@example.com", role="admin", status=AccountStatus.ACTIVE)
    operations = {event.operation for event in audit_service.list_events(admin)}
    assert "file_delete" in operations

    recovered = client.post(f"/api/files/{item_id}/recover", headers=headers).json()["data"]
    assert recovered["deleted"] is False
    listing_after = client.get("/api/files/list", headers=headers).json()["data"]["files"]
    assert any(item["item_id"] == item_id for item in listing_after)
