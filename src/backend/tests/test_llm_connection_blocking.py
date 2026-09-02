import os

from fastapi.testclient import TestClient

os.environ.setdefault("JWT_SECRET", "test-secret-value-with-32-characters")

from app.main import create_app
from app.persistence import SQLiteDatabase, SQLiteRepository
from auth import AuthenticationService, JWTService
from llm import LLMConfigService, LLMConnectionService
from llm.connection import LLMConnectionError
from llm.secrets import EnvSecretReader


class FakeProbe:
    def __init__(self, fail: bool = False) -> None:
        self.fail = fail

    def check(self, provider, model, base_url, secret) -> None:
        if self.fail:
            raise LLMConnectionError("provider unreachable")


def make_client(tmp_path, env_path=None, probe=None):
    repository = SQLiteRepository(SQLiteDatabase(tmp_path / "llm.db"))
    auth_service = AuthenticationService(
        repository,
        JWTService("test-secret-value-with-32-characters", 60),
    )
    secret_reader = EnvSecretReader(env_path or tmp_path / ".env")
    llm_service = LLMConfigService(repository, secret_reader=secret_reader)
    connection_service = LLMConnectionService(
        repository,
        llm_service,
        secret_reader=secret_reader,
        probe=probe or FakeProbe(),
    )
    client = TestClient(
        create_app(
            auth_service=auth_service,
            llm_service=llm_service,
            llm_connection_service=connection_service,
        )
    )
    return client, auth_service, connection_service, repository


def token(client, auth_service, email, role):
    auth_service.create_user(f"{role}-1", email, "password", role=role)
    response = client.post("/api/auth/login", json={"email": email, "password": "password"})
    return response.json()["data"]["token"]


def write_env(tmp_path):
    env_path = tmp_path / ".env"
    env_path.write_text("OPENAI_API_KEY=sk-test-secret\n", encoding="utf-8")
    return env_path


def config_payload():
    return {
        "generation_provider": "openai",
        "generation_model": "gpt-4.1",
        "embedding_provider": "openai",
        "embedding_model": "text-embedding-3-small",
        "provider_base_urls": {"openai": "https://api.openai.com/v1"},
        "admin_model_entries": {},
    }


def test_config_saves_independently_of_test_connection(tmp_path):
    # Provider offline (probe fails) but configuration still saves.
    client, auth_service, _conn, _repo = make_client(tmp_path, write_env(tmp_path), probe=FakeProbe(fail=True))
    admin = token(client, auth_service, "admin@example.com", "admin")
    headers = {"Authorization": f"Bearer {admin}"}

    saved = client.put("/api/admin/llm/configuration", json=config_payload(), headers=headers)
    tested = client.post("/api/admin/llm/test-connection", json={"purpose": "generation"}, headers=headers)

    assert saved.status_code == 200
    assert tested.status_code == 200
    assert tested.json()["data"]["ok"] is False
    assert tested.json()["data"]["error"] == "provider unreachable"


def test_test_connection_result_is_not_persisted_as_configure_state(tmp_path):
    client, auth_service, _conn, repository = make_client(tmp_path, write_env(tmp_path))
    admin = token(client, auth_service, "admin@example.com", "admin")
    headers = {"Authorization": f"Bearer {admin}"}

    client.put("/api/admin/llm/configuration", json=config_payload(), headers=headers)
    client.post("/api/admin/llm/test-connection", json={"purpose": "generation"}, headers=headers)

    stored = repository.get("llm_configuration", "global").payload
    assert "verified" not in stored
    assert "test_connection_state" not in stored
    assert "configure_state" not in stored


def test_runtime_state_is_logged_distinctly_and_drives_blocking(tmp_path):
    client, auth_service, connection_service, _repo = make_client(tmp_path, write_env(tmp_path))
    admin = token(client, auth_service, "admin@example.com", "admin")
    headers = {"Authorization": f"Bearer {admin}"}
    client.put("/api/admin/llm/configuration", json=config_payload(), headers=headers)

    # With config + secret and no runtime failure, workflows are unblocked.
    status = client.get("/api/llm/blocking-status", headers=headers).json()["data"]
    assert status["blocked"] is False

    # A failed runtime call is logged and flips the determination to blocked.
    connection_service.record_runtime_state(provider="openai", model="gpt-4.1", ok=False, error="timeout")
    runtime = client.get("/api/admin/llm/runtime-state", headers=headers).json()["data"]["states"]
    assert runtime[0]["ok"] is False
    blocked = client.get("/api/llm/blocking-status", headers=headers).json()["data"]
    assert blocked["blocked"] is True
    assert any("runtime connection" in reason for reason in blocked["reasons"])


def test_workflows_blocked_without_valid_configuration(tmp_path):
    # No .env secret -> blocked with reason and admin contact path.
    client, auth_service, _conn, _repo = make_client(tmp_path)
    user = token(client, auth_service, "user@example.com", "user")
    headers = {"Authorization": f"Bearer {user}"}

    status = client.get("/api/llm/blocking-status", headers=headers).json()["data"]
    assert status["blocked"] is True
    assert status["contact_admin"] is not None
    assert any("secret" in reason for reason in status["reasons"])
