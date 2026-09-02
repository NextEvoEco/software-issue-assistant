import os

import pytest
from fastapi.testclient import TestClient

os.environ.setdefault("JWT_SECRET", "test-secret-value-with-32-characters")

from app.main import create_app
from app.persistence import SQLiteDatabase, SQLiteRepository
from audit import AuditService
from auth import AuthenticationService, JWTService
from settings import PersonalSettingsService


def make_client(tmp_path):
    repository = SQLiteRepository(SQLiteDatabase(tmp_path / "authz.db"))
    auth_service = AuthenticationService(
        repository,
        JWTService("test-secret-value-with-32-characters", 60),
    )
    client = TestClient(
        create_app(
            auth_service=auth_service,
            audit_service=AuditService(repository),
            personal_settings_service=PersonalSettingsService(repository),
        )
    )
    return client, auth_service


def login_token(client: TestClient, email: str, password: str) -> str:
    response = client.post("/api/auth/login", json={"email": email, "password": password})
    assert response.status_code == 200
    return response.json()["data"]["token"]


def test_protected_route_rejects_missing_session(tmp_path):
    client, _auth_service = make_client(tmp_path)

    response = client.get("/api/authz/admin-check")

    assert response.status_code == 401
    assert response.json()["error"]["code"] == "authentication_failed"


def test_admin_only_route_allows_admin_and_denies_user_with_forbidden_details(tmp_path):
    client, auth_service = make_client(tmp_path)
    auth_service.create_user("admin-1", "admin@example.com", "password", role="admin")
    auth_service.create_user("user-1", "user@example.com", "password", role="user")

    admin_token = login_token(client, "admin@example.com", "password")
    user_token = login_token(client, "user@example.com", "password")

    admin_response = client.get(
        "/api/authz/admin-check",
        headers={"Authorization": f"Bearer {admin_token}"},
    )
    user_response = client.get(
        "/api/authz/admin-check",
        headers={"Authorization": f"Bearer {user_token}"},
    )

    assert admin_response.status_code == 200
    assert admin_response.json()["data"]["authorized"] is True
    assert user_response.status_code == 403
    error = user_response.json()["error"]
    assert error["code"] == "authorization_failed"
    assert error["details"]["required_role"] == "admin"
    assert error["details"]["current_role"] == "user"
    assert error["details"]["contact_admin"] == "admin@example.com"


def test_current_user_ownership_is_enforced(tmp_path):
    client, auth_service = make_client(tmp_path)
    auth_service.create_user("user-1", "one@example.com", "password")
    auth_service.create_user("user-2", "two@example.com", "password")
    token = login_token(client, "one@example.com", "password")

    own_response = client.get(
        "/api/authz/users/user-1/ownership-check",
        headers={"Authorization": f"Bearer {token}"},
    )
    other_response = client.get(
        "/api/authz/users/user-2/ownership-check",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert own_response.status_code == 200
    assert other_response.status_code == 403
    assert other_response.json()["error"]["details"]["owner_user_id"] == "user-2"


def test_user_has_exactly_one_supported_role(tmp_path):
    _client, auth_service = make_client(tmp_path)

    user = auth_service.create_user("user-1", "user@example.com", "password", role="user")

    assert user.role == "user"
    with pytest.raises(ValueError, match="Unsupported role"):
        auth_service.create_user("user-2", "bad@example.com", "password", role="admin,user")
