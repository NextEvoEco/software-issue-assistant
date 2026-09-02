import os

from fastapi.testclient import TestClient

os.environ.setdefault("JWT_SECRET", "test-secret-value-with-32-characters")

from app.main import create_app
from app.persistence import SQLiteDatabase, SQLiteRepository
from audit import AuditService
from auth import AuthenticationService, JWTService
from mail import MailService


class FakeSmtpConnector:
    def __init__(self, fail: bool = False) -> None:
        self.fail = fail
        self.tested = []
        self.sent = []

    def test(self, settings, recipient: str) -> None:
        self.tested.append((settings, recipient))
        if self.fail:
            raise RuntimeError("smtp unavailable")

    def send(self, settings, message) -> None:
        self.sent.append((settings, message))
        if self.fail:
            raise RuntimeError("smtp unavailable")


def make_client(tmp_path, connector=None):
    tmp_path.mkdir(parents=True, exist_ok=True)
    repository = SQLiteRepository(SQLiteDatabase(tmp_path / "smtp.db"))
    auth_service = AuthenticationService(
        repository,
        JWTService("test-secret-value-with-32-characters", 60),
    )
    audit_service = AuditService(repository)
    mail_service = MailService(repository, connector=connector or FakeSmtpConnector(), audit_service=audit_service)
    client = TestClient(
        create_app(
            auth_service=auth_service,
            audit_service=audit_service,
            mail_service=mail_service,
        )
    )
    return client, auth_service, mail_service


def login_token(client: TestClient, email: str, password: str) -> str:
    response = client.post("/api/auth/login", json={"email": email, "password": password})
    assert response.status_code == 200
    return response.json()["data"]["token"]


def smtp_payload(encryption: str = "starttls") -> dict:
    return {
        "host": "smtp.example.com",
        "port": 587,
        "username": "noreply@example.com",
        "password": "smtp-secret-value",
        "encryption": encryption,
        "sender_display_name": "Software Issue Assistant",
        "sender_email": "noreply@example.com",
    }


def test_admin_can_save_read_masked_settings_and_test_connection(tmp_path):
    connector = FakeSmtpConnector()
    client, auth_service, _mail_service = make_client(tmp_path, connector)
    auth_service.create_user("admin-1", "admin@example.com", "password", role="admin")
    token = login_token(client, "admin@example.com", "password")

    save_response = client.put(
        "/api/admin/smtp/settings",
        json=smtp_payload(),
        headers={"Authorization": f"Bearer {token}"},
    )
    read_response = client.get(
        "/api/admin/smtp/settings",
        headers={"Authorization": f"Bearer {token}"},
    )
    test_response = client.post(
        "/api/admin/smtp/test",
        json={"recipient": "admin@example.com"},
        headers={"Authorization": f"Bearer {token}"},
    )

    assert save_response.status_code == 200
    settings = read_response.json()["data"]["settings"]
    assert settings["password_configured"] is True
    assert settings["password_mask"] == "********"
    assert "smtp-secret-value" not in str(read_response.json())
    assert test_response.json()["data"] == {"delivered": True, "error": None}
    assert connector.tested[0][1] == "admin@example.com"


def test_user_cannot_read_or_modify_smtp_settings(tmp_path):
    client, auth_service, _mail_service = make_client(tmp_path)
    auth_service.create_user("user-1", "user@example.com", "password", role="user")
    token = login_token(client, "user@example.com", "password")

    read_response = client.get(
        "/api/admin/smtp/settings",
        headers={"Authorization": f"Bearer {token}"},
    )
    save_response = client.put(
        "/api/admin/smtp/settings",
        json=smtp_payload(),
        headers={"Authorization": f"Bearer {token}"},
    )

    assert read_response.status_code == 403
    assert save_response.status_code == 403


def test_plaintext_ssl_tls_and_failure_logging_are_supported(tmp_path):
    connector = FakeSmtpConnector()
    client, auth_service, mail_service = make_client(tmp_path, connector)
    auth_service.create_user("admin-1", "admin@example.com", "password", role="admin")
    token = login_token(client, "admin@example.com", "password")

    for encryption in ["none", "ssl_tls"]:
        response = client.put(
            "/api/admin/smtp/settings",
            json=smtp_payload(encryption),
            headers={"Authorization": f"Bearer {token}"},
        )
        assert response.status_code == 200
        assert response.json()["data"]["settings"]["encryption"] == encryption

    failing_client, failing_auth, failing_mail_service = make_client(tmp_path / "failure", FakeSmtpConnector(fail=True))
    failing_auth.create_user("admin-1", "admin@example.com", "password", role="admin")
    failing_token = login_token(failing_client, "admin@example.com", "password")
    failing_client.put(
        "/api/admin/smtp/settings",
        json=smtp_payload(),
        headers={"Authorization": f"Bearer {failing_token}"},
    )

    result = failing_mail_service.send_notification("user@example.com", "Subject", "Body")

    assert result.delivered is False
    assert result.error == "smtp unavailable"
    assert failing_mail_service.list_failures()[0]["operation"] == "mail_send"
    assert mail_service.list_failures() == []
