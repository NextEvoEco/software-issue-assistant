import os

from fastapi.testclient import TestClient

os.environ.setdefault("JWT_SECRET", "test-secret-value-with-32-characters")

from app.main import create_app
from app.persistence import SQLiteDatabase, SQLiteRepository
from auth import AuthenticationService, JWTService
from llm import LLMConfigService
from llm.providers import SharedProviderClient
from llm.secrets import EnvSecretReader


class FakeDiscovery:
    def list_models(self, provider: str, purpose: str) -> list[str]:
        if provider == "openai" and purpose == "generation":
            return ["gpt-discovered"]
        if provider == "ollama" and purpose == "embedding":
            return ["local-embed"]
        return []


def make_client(tmp_path, env_path=None):
    repository = SQLiteRepository(SQLiteDatabase(tmp_path / "llm.db"))
    auth_service = AuthenticationService(
        repository,
        JWTService("test-secret-value-with-32-characters", 60),
    )
    llm_service = LLMConfigService(
        repository,
        secret_reader=EnvSecretReader(env_path or tmp_path / ".env"),
        shared_client=SharedProviderClient(FakeDiscovery()),
    )
    client = TestClient(create_app(auth_service=auth_service, llm_service=llm_service))
    return client, auth_service


def login_token(client: TestClient, email: str, password: str) -> str:
    response = client.post("/api/auth/login", json={"email": email, "password": password})
    assert response.status_code == 200
    return response.json()["data"]["token"]


def config_payload() -> dict:
    return {
        "generation_provider": "claude",
        "generation_model": "claude-3-5-sonnet",
        "embedding_provider": "openai",
        "embedding_model": "text-embedding-3-small",
        "provider_base_urls": {
            "openai": "https://api.openai.com/v1",
            "claude": "https://api.anthropic.com",
            "ollama": "http://localhost:11434",
        },
        "admin_model_entries": {
            "claude": {"generation": ["claude-admin-model"]},
            "openai": {"embedding": ["custom-embedding"]},
        },
    }


def test_only_admins_can_view_and_modify_llm_configuration(tmp_path):
    client, auth_service = make_client(tmp_path)
    auth_service.create_user("admin-1", "admin@example.com", "password", role="admin")
    auth_service.create_user("user-1", "user@example.com", "password", role="user")
    admin_token = login_token(client, "admin@example.com", "password")
    user_token = login_token(client, "user@example.com", "password")

    denied = client.get("/api/admin/llm/configuration", headers={"Authorization": f"Bearer {user_token}"})
    saved = client.put(
        "/api/admin/llm/configuration",
        json=config_payload(),
        headers={"Authorization": f"Bearer {admin_token}"},
    )
    fetched = client.get("/api/admin/llm/configuration", headers={"Authorization": f"Bearer {admin_token}"})

    assert denied.status_code == 403
    assert saved.status_code == 200
    config = fetched.json()["data"]["configuration"]
    assert config["generation_provider"] == "claude"
    assert config["generation_model"] == "claude-3-5-sonnet"
    assert config["embedding_provider"] == "openai"
    assert config["embedding_model"] == "text-embedding-3-small"
    assert fetched.json()["data"]["providers"] == ["openai", "claude", "ollama"]
    assert fetched.json()["data"]["runtime_adapter_providers"] == ["openai", "claude", "ollama"]


def test_env_secrets_are_masked_and_plaintext_is_not_returned(tmp_path):
    env_path = tmp_path / ".env"
    env_path.write_text("OPENAI_API_KEY=sk-test-secret\nANTHROPIC_API_KEY=anthropic-secret\n", encoding="utf-8")
    client, auth_service = make_client(tmp_path, env_path)
    auth_service.create_user("admin-1", "admin@example.com", "password", role="admin")
    token = login_token(client, "admin@example.com", "password")

    response = client.get("/api/admin/llm/secrets", headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 200
    payload = response.json()
    assert "sk-test-secret" not in str(payload)
    assert "anthropic-secret" not in str(payload)
    openai = next(item for item in payload["data"]["secrets"] if item["provider"] == "openai")
    claude = next(item for item in payload["data"]["secrets"] if item["provider"] == "claude")
    ollama = next(item for item in payload["data"]["secrets"] if item["provider"] == "ollama")
    assert openai["configured"] is True
    assert claude["configured"] is True
    assert ollama["configured"] is False
    assert openai["mask"].startswith("sk")


def test_model_lists_merge_static_admin_provider_and_ollama_sources(tmp_path):
    client, auth_service = make_client(tmp_path)
    auth_service.create_user("admin-1", "admin@example.com", "password", role="admin")
    token = login_token(client, "admin@example.com", "password")

    client.put(
        "/api/admin/llm/configuration",
        json=config_payload(),
        headers={"Authorization": f"Bearer {token}"},
    )
    openai_generation = client.get(
        "/api/admin/llm/models/openai/generation",
        headers={"Authorization": f"Bearer {token}"},
    )
    custom_embedding = client.post(
        "/api/admin/llm/models/openai/embedding",
        json={"model_id": "manual-embedding"},
        headers={"Authorization": f"Bearer {token}"},
    )
    ollama_embedding = client.get(
        "/api/admin/llm/models/ollama/embedding",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert openai_generation.status_code == 200
    assert "gpt-4.1" in openai_generation.json()["data"]["sources"]["static_defaults"]
    assert "gpt-discovered" in openai_generation.json()["data"]["sources"]["provider_discovery"]
    assert "manual-embedding" in custom_embedding.json()["data"]["sources"]["admin_entries"]
    assert "custom-embedding" in custom_embedding.json()["data"]["sources"]["admin_entries"]
    assert "local-embed" in ollama_embedding.json()["data"]["sources"]["ollama_local_discovery"]
