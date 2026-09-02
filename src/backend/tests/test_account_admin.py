import os

from fastapi.testclient import TestClient

os.environ.setdefault("JWT_SECRET", "test-secret-value-with-32-characters")

from accounts import AccountAdminService
from app.main import create_app
from app.persistence import SQLiteDatabase, SQLiteRepository
from audit import AuditService
from auth import AuthenticationService, JWTService
from mail import MailService


class FakeConnector:
    def test(self, settings, recipient):
        pass

    def send(self, settings, message):
        self.sent = getattr(self, "sent", [])
        self.sent.append((settings, message))


def make_client(tmp_path):
    repository = SQLiteRepository(SQLiteDatabase(tmp_path / "accounts.db"))
    auth_service = AuthenticationService(
        repository,
        JWTService("test-secret-value-with-32-characters", 60),
    )
    audit_service = AuditService(repository)
    mail_service = MailService(repository, connector=FakeConnector(), audit_service=audit_service)
    account_service = AccountAdminService(repository, audit_service=audit_service, mail_service=mail_service)
    client = TestClient(
        create_app(
            auth_service=auth_service,
            audit_service=audit_service,
            mail_service=mail_service,
            account_service=account_service,
        )
    )
    return client, auth_service, audit_service


def login_token(client: TestClient, email: str, password: str) -> str:
    response = client.post("/api/auth/login", json={"email": email, "password": password})
    assert response.status_code == 200
    return response.json()["data"]["token"]


def admin_headers(client, auth_service):
    auth_service.create_user("admin-1", "admin@example.com", "password", role="admin")
    token = login_token(client, "admin@example.com", "password")
    return {"Authorization": f"Bearer {token}"}


def test_admin_lists_accounts_with_stats_and_filters(tmp_path):
    client, auth_service, _audit = make_client(tmp_path)
    headers = admin_headers(client, auth_service)
    auth_service.create_user("user-1", "alice@example.com", "password", role="user")
    auth_service.create_user("user-2", "bob@example.com", "password", role="user")

    listing = client.get("/api/admin/accounts", headers=headers).json()["data"]
    assert listing["total"] == 3
    assert listing["active"] == 3
    assert listing["inactive"] == 0

    filtered = client.get("/api/admin/accounts", params={"query": "alice"}, headers=headers).json()["data"]
    assert [item["email"] for item in filtered["accounts"]] == ["alice@example.com"]

    admins = client.get("/api/admin/accounts", params={"role": "admin"}, headers=headers).json()["data"]
    assert [item["email"] for item in admins["accounts"]] == ["admin@example.com"]


def test_admin_creates_and_manages_account_lifecycle(tmp_path):
    client, auth_service, audit_service = make_client(tmp_path)
    headers = admin_headers(client, auth_service)

    created = client.post(
        "/api/admin/accounts",
        json={"email": "carol@example.com", "password": "initial-pass", "role": "user"},
        headers=headers,
    )
    assert created.status_code == 200
    user_id = created.json()["data"]["account"]["user_id"]
    assert created.json()["data"]["account"]["role"] == "user"

    role_changed = client.put(
        f"/api/admin/accounts/{user_id}/role",
        json={"role": "admin"},
        headers=headers,
    )
    assert role_changed.json()["data"]["account"]["role"] == "admin"

    deactivated = client.put(
        f"/api/admin/accounts/{user_id}/status",
        json={"status": "inactive"},
        headers=headers,
    )
    assert deactivated.json()["data"]["account"]["status"] == "inactive"

    reset = client.post(
        f"/api/admin/accounts/{user_id}/reset-password",
        json={"new_password": "brand-new-pass"},
        headers=headers,
    )
    assert reset.status_code == 200

    # New account creation and changes are audit-logged.
    events = {event.operation for event in audit_service.list_events(_admin_user(auth_service))}
    assert {"account_create", "account_role_change", "account_inactive", "account_password_reset"} <= events


def test_duplicate_email_is_rejected(tmp_path):
    client, auth_service, _audit = make_client(tmp_path)
    headers = admin_headers(client, auth_service)
    client.post(
        "/api/admin/accounts",
        json={"email": "dupe@example.com", "password": "p", "role": "user"},
        headers=headers,
    )
    duplicate = client.post(
        "/api/admin/accounts",
        json={"email": "dupe@example.com", "password": "p", "role": "user"},
        headers=headers,
    )
    assert duplicate.status_code == 422


def test_user_cannot_access_account_administration(tmp_path):
    client, auth_service, _audit = make_client(tmp_path)
    auth_service.create_user("user-1", "user@example.com", "password", role="user")
    token = login_token(client, "user@example.com", "password")
    headers = {"Authorization": f"Bearer {token}"}

    listing = client.get("/api/admin/accounts", headers=headers)
    creation = client.post(
        "/api/admin/accounts",
        json={"email": "x@example.com", "password": "p", "role": "user"},
        headers=headers,
    )
    assert listing.status_code == 403
    assert creation.status_code == 403


def _admin_user(auth_service):
    from auth.models import AccountStatus, AuthenticatedUser

    return AuthenticatedUser(user_id="admin-1", email="admin@example.com", role="admin", status=AccountStatus.ACTIVE)
