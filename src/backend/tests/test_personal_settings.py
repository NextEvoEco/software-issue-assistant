import os

from fastapi.testclient import TestClient

os.environ.setdefault("JWT_SECRET", "test-secret-value-with-32-characters")

from app.main import create_app
from app.persistence import SQLiteDatabase, SQLiteRepository
from auth import AuthenticationService, JWTService
from settings import PersonalSettingsService
from settings.models import MAX_AVATAR_BYTES


def make_client(tmp_path):
    repository = SQLiteRepository(SQLiteDatabase(tmp_path / "settings.db"))
    auth_service = AuthenticationService(
        repository,
        JWTService("test-secret-value-with-32-characters", 60),
    )
    settings_service = PersonalSettingsService(repository)
    client = TestClient(
        create_app(
            auth_service=auth_service,
            personal_settings_service=settings_service,
        )
    )
    return client, auth_service


def login_token(client: TestClient, email: str, password: str) -> str:
    response = client.post("/api/auth/login", json={"email": email, "password": password})
    assert response.status_code == 200
    return response.json()["data"]["token"]


def test_user_can_view_and_update_only_own_personal_settings(tmp_path):
    client, auth_service = make_client(tmp_path)
    auth_service.create_user("user-1", "one@example.com", "password")
    auth_service.create_user("user-2", "two@example.com", "password")
    token = login_token(client, "one@example.com", "password")

    get_response = client.get("/api/settings/me", headers={"Authorization": f"Bearer {token}"})
    update_response = client.put(
        "/api/settings/me",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "display_name": "Wei Chen",
            "locale": "zh-TW",
            "theme": "dark",
            "avatar": {
                "file_name": "avatar.png",
                "media_type": "image/png",
                "size_bytes": 4096,
            },
        },
    )
    persisted_response = client.get("/api/settings/me", headers={"Authorization": f"Bearer {token}"})
    other_response = client.get(
        "/api/settings/users/user-2",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert get_response.status_code == 200
    assert get_response.json()["data"]["email"] == "one@example.com"
    assert update_response.status_code == 200
    assert update_response.json()["data"]["display_name"] == "Wei Chen"
    assert persisted_response.json()["data"]["locale"] == "zh-TW"
    assert persisted_response.json()["data"]["theme"] == "dark"
    assert persisted_response.json()["data"]["avatar"]["media_type"] == "image/png"
    assert other_response.status_code == 403


def test_personal_settings_validate_locale_theme_and_avatar(tmp_path):
    client, auth_service = make_client(tmp_path)
    auth_service.create_user("user-1", "one@example.com", "password")
    token = login_token(client, "one@example.com", "password")

    unsupported_locale = client.put(
        "/api/settings/me",
        headers={"Authorization": f"Bearer {token}"},
        json={"display_name": "Wei", "locale": "de-DE", "theme": "light", "avatar": None},
    )
    unsupported_avatar = client.put(
        "/api/settings/me",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "display_name": "Wei",
            "locale": "en-US",
            "theme": "light",
            "avatar": {
                "file_name": "avatar.gif",
                "media_type": "image/gif",
                "size_bytes": 100,
            },
        },
    )
    oversized_avatar = client.put(
        "/api/settings/me",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "display_name": "Wei",
            "locale": "en-US",
            "theme": "light",
            "avatar": {
                "file_name": "avatar.png",
                "media_type": "image/png",
                "size_bytes": MAX_AVATAR_BYTES + 1,
            },
        },
    )

    assert unsupported_locale.status_code == 422
    assert unsupported_avatar.status_code == 422
    assert oversized_avatar.status_code == 422
