"""STS-TC-INT-001 - login, authorization, and audit integration at the API boundary.

Audit persistence and the admin-only log screen belong to T03; this suite verifies that
the events are emitted through the shared contract.
"""

from __future__ import annotations

from typing import Annotated

import pytest
from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

from app.persistence.audit_repository import SqliteAuditRecorder
from app.api.security import current_identity, require_admin
from app.domain.audit import AuditEventType
from app.domain.identity import AuthFailure, IdentityContext, UserAccount
from app.services.auth_session import AuthSessionService

from .conftest import ADMIN_PASSWORD, USER_PASSWORD, auth_header, sign_in


@pytest.fixture
def probe_client(client: TestClient) -> TestClient:
    """Adds probe routes so the shared dependencies can be exercised over HTTP.

    They live in the test rather than in the product so T02 does not ship an endpoint no
    feature needs; T03 onward attach `require_admin` to real admin routes.
    """
    application: FastAPI = client.app  # type: ignore[assignment]

    @application.get("/api/_probe/authenticated")
    def _authenticated(
        identity: Annotated[IdentityContext, Depends(current_identity)],
    ) -> dict[str, str]:
        return {"email": identity.email}

    @application.get("/api/_probe/admin")
    def _admin_only(identity: Annotated[IdentityContext, Depends(require_admin)]) -> dict[str, str]:
        return {"email": identity.email}

    return client


@pytest.mark.usefixtures("admin_account")
def test_valid_credentials_return_a_session_and_the_signed_in_identity(
    client: TestClient,
) -> None:
    response = client.post(
        "/api/auth/login",
        json={"email": "wei.chen@example.com", "password": ADMIN_PASSWORD},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["token"]
    assert body["expires_at"]
    assert body["user"] == {
        "id": body["user"]["id"],
        "email": "wei.chen@example.com",
        "display_name": "Wei Chen",
        "role": "admin",
    }


@pytest.mark.usefixtures("admin_account")
def test_invalid_credentials_return_401_in_the_shared_envelope(client: TestClient) -> None:
    response = client.post(
        "/api/auth/login",
        json={"email": "wei.chen@example.com", "password": "nope"},
    )

    assert response.status_code == 401
    body = response.json()
    assert set(body) == {"status", "message", "details"}
    assert body["status"] == "authentication_failure"
    assert body["details"]["reason"] == AuthFailure.INVALID_CREDENTIALS.value


@pytest.mark.usefixtures("admin_account")
def test_a_login_response_never_carries_the_password_back(client: TestClient) -> None:
    response = client.post(
        "/api/auth/login",
        json={"email": "wei.chen@example.com", "password": ADMIN_PASSWORD},
    )

    assert ADMIN_PASSWORD not in response.text
    assert "password" not in response.json()["user"]


def test_a_malformed_login_payload_is_a_validation_failure(client: TestClient) -> None:
    response = client.post("/api/auth/login", json={"email": "not-an-email", "password": ""})

    assert response.status_code == 422
    assert response.json()["status"] == "validation_failure"


@pytest.mark.usefixtures("admin_account")
def test_a_locked_account_returns_everything_the_locked_screen_must_display(
    client: TestClient,
    auth_service: AuthSessionService,
) -> None:
    for _ in range(5):
        client.post(
            "/api/auth/login",
            json={"email": "wei.chen@example.com", "password": "nope"},
        )

    response = client.post(
        "/api/auth/login",
        json={"email": "wei.chen@example.com", "password": ADMIN_PASSWORD},
    )

    assert response.status_code == 401
    details = response.json()["details"]
    assert details["reason"] == AuthFailure.ACCOUNT_LOCKED.value
    assert details["email"] == "wei.chen@example.com"
    assert details["failed_attempts"] == "5"
    assert details["locked_at"]
    assert details["unlocks_at"]
    assert auth_service is not None


@pytest.mark.usefixtures("admin_account")
def test_a_protected_route_rejects_an_anonymous_caller(probe_client: TestClient) -> None:
    response = probe_client.get("/api/_probe/authenticated")

    assert response.status_code == 401
    assert response.json()["details"]["reason"] == "not_authenticated"


@pytest.mark.usefixtures("admin_account")
def test_a_protected_route_accepts_a_valid_session(probe_client: TestClient) -> None:
    token = sign_in(probe_client, "wei.chen@example.com", ADMIN_PASSWORD)

    response = probe_client.get("/api/_probe/authenticated", headers=auth_header(token))

    assert response.status_code == 200
    assert response.json()["email"] == "wei.chen@example.com"


@pytest.mark.usefixtures("admin_account")
def test_an_admin_reaches_an_admin_only_route(probe_client: TestClient) -> None:
    token = sign_in(probe_client, "wei.chen@example.com", ADMIN_PASSWORD)

    assert probe_client.get("/api/_probe/admin", headers=auth_header(token)).status_code == 200


@pytest.mark.usefixtures("user_account")
def test_a_user_is_refused_an_admin_only_route_with_403_and_both_roles(
    probe_client: TestClient,
) -> None:
    token = sign_in(probe_client, "viewer.lee@example.com", USER_PASSWORD)

    response = probe_client.get("/api/_probe/admin", headers=auth_header(token))

    assert response.status_code == 403
    body = response.json()
    assert body["status"] == "authorization_failure"
    assert body["details"]["required_role"] == "admin"
    assert body["details"]["current_role"] == "user"


@pytest.mark.usefixtures("admin_account")
def test_a_garbage_bearer_token_is_refused(probe_client: TestClient) -> None:
    response = probe_client.get("/api/_probe/authenticated", headers=auth_header("garbage"))

    assert response.status_code == 401
    assert response.json()["details"]["reason"] == AuthFailure.SESSION_INVALID.value


@pytest.mark.usefixtures("admin_account")
def test_the_session_endpoint_reports_the_current_identity(client: TestClient) -> None:
    token = sign_in(client, "wei.chen@example.com", ADMIN_PASSWORD)

    response = client.get("/api/auth/session", headers=auth_header(token))

    assert response.status_code == 200
    assert response.json()["role"] == "admin"


@pytest.mark.usefixtures("admin_account")
def test_logout_requires_a_session_and_is_audited(
    client: TestClient,
    audit: SqliteAuditRecorder,
) -> None:
    assert client.post("/api/auth/logout").status_code == 401

    token = sign_in(client, "wei.chen@example.com", ADMIN_PASSWORD)
    response = client.post("/api/auth/logout", headers=auth_header(token))

    assert response.status_code == 200
    assert response.json() == {"ended": True}
    assert any(event.event_type is AuditEventType.LOGOUT for event in audit.recent())


@pytest.mark.usefixtures("admin_account")
def test_successful_and_failed_logins_are_both_audited_with_an_ip_address(
    client: TestClient,
    audit: SqliteAuditRecorder,
) -> None:
    client.post("/api/auth/login", json={"email": "wei.chen@example.com", "password": "nope"})
    client.post(
        "/api/auth/login",
        json={"email": "wei.chen@example.com", "password": ADMIN_PASSWORD},
    )

    events = list(audit.recent())
    types = [event.event_type for event in events]

    assert AuditEventType.LOGIN_FAILED in types
    assert AuditEventType.LOGIN_SUCCEEDED in types
    assert all(event.ip_address for event in events)


def test_accounts_are_stored_with_one_role_each(
    admin_account: UserAccount,
    user_account: UserAccount,
) -> None:
    assert admin_account.role.value == "admin"
    assert user_account.role.value == "user"
    assert admin_account.role is not user_account.role
