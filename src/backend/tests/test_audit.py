import os

from fastapi.testclient import TestClient

os.environ.setdefault("JWT_SECRET", "test-secret-value-with-32-characters")

from app.main import create_app
from app.persistence import SQLiteDatabase, SQLiteRepository
from audit import AuditService
from auth import AuthenticationService, JWTService


def make_client(tmp_path):
    repository = SQLiteRepository(SQLiteDatabase(tmp_path / "audit.db"))
    auth_service = AuthenticationService(
        repository,
        JWTService("test-secret-value-with-32-characters", 60),
    )
    audit_service = AuditService(repository)
    client = TestClient(create_app(auth_service=auth_service, audit_service=audit_service))
    return client, auth_service, audit_service


def login_token(client: TestClient, email: str, password: str) -> str:
    response = client.post("/api/auth/login", json={"email": email, "password": password})
    assert response.status_code == 200
    return response.json()["data"]["token"]


def test_login_success_and_failure_are_recorded_with_retention_marker(tmp_path):
    client, auth_service, _audit_service = make_client(tmp_path)
    auth_service.create_user("admin-1", "admin@example.com", "password", role="admin")

    failed = client.post("/api/auth/login", json={"email": "admin@example.com", "password": "bad"})
    succeeded = client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "password"},
    )
    token = succeeded.json()["data"]["token"]
    audit_response = client.get("/api/audit/events", headers={"Authorization": f"Bearer {token}"})

    assert failed.status_code == 401
    assert audit_response.status_code == 200
    events = audit_response.json()["data"]["events"]
    results = {event["result"] for event in events}
    assert {"failure", "success"}.issubset(results)
    assert all(event["operation"] == "login" for event in events)
    assert all(event["ip_address"] for event in events)
    assert all(event["retention_expires_at"] > event["timestamp"] for event in events)


def test_only_admins_can_read_audit_events(tmp_path):
    client, auth_service, audit_service = make_client(tmp_path)
    auth_service.create_user("admin-1", "admin@example.com", "password", role="admin")
    auth_service.create_user("user-1", "user@example.com", "password", role="user")
    audit_service.record_event(
        operation="account_role_change",
        result="success",
        ip_address="127.0.0.1",
        user_id="admin-1",
        user_email="admin@example.com",
    )

    admin_token = login_token(client, "admin@example.com", "password")
    user_token = login_token(client, "user@example.com", "password")

    admin_response = client.get("/api/audit/events", headers={"Authorization": f"Bearer {admin_token}"})
    user_response = client.get("/api/audit/events", headers={"Authorization": f"Bearer {user_token}"})

    assert admin_response.status_code == 200
    assert any(
        event["operation"] == "account_role_change"
        for event in admin_response.json()["data"]["events"]
    )
    assert user_response.status_code == 403
    assert user_response.json()["error"]["details"]["required_role"] == "admin"
