import os

import pytest
from fastapi.testclient import TestClient

os.environ.setdefault("JWT_SECRET", "test-secret-value-with-32-characters")

from app.main import create_app
from app.persistence import SQLiteDatabase, SQLiteRepository
from auth import AccountStatus, AuthenticationService, JWTError, JWTService


def make_auth_service(tmp_path, expiration_minutes: int = 60) -> AuthenticationService:
    repository = SQLiteRepository(SQLiteDatabase(tmp_path / "auth.db"))
    return AuthenticationService(
        repository,
        JWTService("test-secret-value-with-32-characters", expiration_minutes),
    )


def make_client(tmp_path, expiration_minutes: int = 60) -> tuple[TestClient, AuthenticationService]:
    auth_service = make_auth_service(tmp_path, expiration_minutes)
    client = TestClient(
        create_app(
            auth_service=auth_service,
        )
    )
    return client, auth_service


def test_active_user_login_issues_jwt_and_session_validates(tmp_path):
    client, auth_service = make_client(tmp_path)
    auth_service.create_user(
        "user-1",
        "wei.chen@example.com",
        "correct-password",
        role="admin",
    )

    response = client.post(
        "/api/auth/login",
        json={"email": "wei.chen@example.com", "password": "correct-password"},
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["ok"] is True
    assert payload["data"]["token_type"] == "bearer"
    token = payload["data"]["token"]
    assert token.count(".") == 2
    assert payload["data"]["user"] == {
        "id": "user-1",
        "email": "wei.chen@example.com",
        "role": "admin",
        "status": "active",
    }

    session_response = client.get("/api/auth/session", headers={"Authorization": f"Bearer {token}"})
    assert session_response.status_code == 200
    assert session_response.json()["data"]["user"]["email"] == "wei.chen@example.com"


def test_invalid_credentials_return_authentication_error(tmp_path):
    client, auth_service = make_client(tmp_path)
    auth_service.create_user("user-1", "wei.chen@example.com", "correct-password")

    response = client.post(
        "/api/auth/login",
        json={"email": "wei.chen@example.com", "password": "wrong-password"},
    )

    assert response.status_code == 401
    payload = response.json()
    assert payload["ok"] is False
    assert payload["error"]["code"] == "authentication_failed"
    assert "password" not in str(payload)


def test_inactive_user_cannot_obtain_session(tmp_path):
    client, auth_service = make_client(tmp_path)
    auth_service.create_user(
        "user-1",
        "inactive@example.com",
        "correct-password",
        status=AccountStatus.INACTIVE,
    )

    response = client.post(
        "/api/auth/login",
        json={"email": "inactive@example.com", "password": "correct-password"},
    )

    assert response.status_code == 401
    assert response.json()["error"]["code"] == "authentication_failed"


def test_locked_user_receives_locked_state_without_session(tmp_path):
    client, auth_service = make_client(tmp_path)
    auth_service.create_user(
        "user-1",
        "locked@example.com",
        "correct-password",
        status=AccountStatus.LOCKED,
        locked_details={
            "locked_at": "2026-09-02T12:15:00+08:00",
            "failed_attempts": 5,
            "unlocks_at": "2026-09-02T12:30:00+08:00",
        },
    )

    response = client.post(
        "/api/auth/login",
        json={"email": "locked@example.com", "password": "correct-password"},
    )

    assert response.status_code == 423
    payload = response.json()
    assert payload["ok"] is True
    assert payload["data"]["state"] == "locked"
    assert "token" not in payload["data"]


def test_expired_jwt_is_rejected(tmp_path):
    auth_service = make_auth_service(tmp_path, expiration_minutes=-1)
    auth_service.create_user("user-1", "wei.chen@example.com", "correct-password")
    _, token = auth_service.authenticate("wei.chen@example.com", "correct-password")

    with pytest.raises(JWTError):
        auth_service.jwt_service.validate(token)


def test_logout_endpoint_returns_logged_out_state(tmp_path):
    client, _auth_service = make_client(tmp_path)

    response = client.post("/api/auth/logout")

    assert response.status_code == 200
    assert response.json()["data"] == {"state": "logged_out"}

