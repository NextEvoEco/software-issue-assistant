"""Admin API: listing, mutations, audit, SMTP, and role enforcement."""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from app.domain.identity import UserAccount

from .conftest import ADMIN_PASSWORD, USER_PASSWORD, auth_header, sign_in


@pytest.mark.usefixtures("admin_account", "user_account")
def test_admin_can_list_and_filter_accounts(client: TestClient) -> None:
    token = sign_in(client, "wei.chen@example.com", ADMIN_PASSWORD)
    response = client.get("/api/admin/accounts", headers=auth_header(token))
    assert response.status_code == 200
    body = response.json()
    assert body["counts"]["total"] == 2
    assert body["counts"]["active"] == 2
    emails = [row["email"] for row in body["accounts"]]
    assert "wei.chen@example.com" in emails
    assert all("password" not in row and "password_hash" not in row for row in body["accounts"])

    filtered = client.get(
        "/api/admin/accounts",
        params={"role": "user"},
        headers=auth_header(token),
    )
    assert [row["email"] for row in filtered.json()["accounts"]] == ["viewer.lee@example.com"]


@pytest.mark.usefixtures("user_account")
def test_user_cannot_list_accounts_or_read_audit_or_smtp(client: TestClient) -> None:
    token = sign_in(client, "viewer.lee@example.com", USER_PASSWORD)
    headers = auth_header(token)
    for path in ("/api/admin/accounts", "/api/admin/audit", "/api/admin/smtp"):
        response = client.get(path, headers=headers)
        assert response.status_code == 403, path
        assert response.json()["details"]["required_role"] == "admin"
        assert response.json()["details"]["current_role"] == "user"


@pytest.mark.usefixtures("admin_account", "user_account")
def test_create_role_status_unlock_and_reset_are_audited(
    client: TestClient, user_account: UserAccount
) -> None:
    token = sign_in(client, "wei.chen@example.com", ADMIN_PASSWORD)
    headers = auth_header(token)

    created = client.post(
        "/api/admin/accounts",
        json={
            "email": "added@example.com",
            "password": "temporary-pass",
            "role": "user",
        },
        headers=headers,
    )
    assert created.status_code == 200
    account_id = created.json()["id"]
    assert created.json()["mail_delivered"] is True

    role = client.patch(
        f"/api/admin/accounts/{account_id}/role",
        json={"role": "admin"},
        headers=headers,
    )
    assert role.json()["role"] == "admin"

    status = client.patch(
        f"/api/admin/accounts/{user_account.id}/status",
        json={"status": "inactive"},
        headers=headers,
    )
    assert status.json()["status"] == "inactive"

    reset = client.post(
        f"/api/admin/accounts/{account_id}/password-reset",
        json={"password": "new-temporary"},
        headers=headers,
    )
    assert reset.status_code == 200

    audit = client.get("/api/admin/audit", headers=headers)
    types = {event["event_type"] for event in audit.json()["events"]}
    assert "account_created" in types
    assert "role_changed" in types
    assert "account_status_changed" in types
    assert "password_reset" in types
    assert audit.json()["summary"]["total"] >= 4


@pytest.mark.usefixtures("admin_account")
def test_smtp_get_never_returns_the_password(client: TestClient) -> None:
    token = sign_in(client, "wei.chen@example.com", ADMIN_PASSWORD)
    headers = auth_header(token)
    saved = client.put(
        "/api/admin/smtp",
        json={
            "host": "smtp.example.com",
            "port": 587,
            "username": "noreply@example.com",
            "password": "never-echo-me",
            "encryption": "starttls",
            "display_name": "SIA",
            "sender_email": "noreply@example.com",
        },
        headers=headers,
    )
    assert saved.status_code == 200
    assert "password" not in saved.json()
    assert saved.json()["password_configured"] is True
    assert "never-echo-me" not in saved.text

    read = client.get("/api/admin/smtp", headers=headers)
    assert "password" not in read.json()
    assert "never-echo-me" not in read.text

    tested = client.post(
        "/api/admin/smtp/test",
        json={"recipient": "admin@example.com"},
        headers=headers,
    )
    assert tested.status_code == 200
