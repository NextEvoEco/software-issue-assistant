"""Personal settings API is always scoped to the signed-in caller."""

from __future__ import annotations

from io import BytesIO

from fastapi.testclient import TestClient

from app.domain.identity import UserAccount

from .conftest import USER_PASSWORD, auth_header, sign_in
from .test_personal_settings import MINIMAL_PNG


def test_user_reads_and_saves_only_own_settings(
    client: TestClient, user_account: UserAccount, admin_account: UserAccount
) -> None:
    token = sign_in(client, "viewer.lee@example.com", USER_PASSWORD)
    headers = auth_header(token)
    response = client.get("/api/settings", headers=headers)
    assert response.status_code == 200
    body = response.json()
    assert body["email"] == "viewer.lee@example.com"
    assert body["user_id"] == user_account.id
    assert body["user_id"] != admin_account.id
    assert body["locale"] == "en"
    assert body["theme"] == "system"

    saved = client.put(
        "/api/settings",
        headers=headers,
        json={"display_name": "Lee Viewer", "locale": "ar", "theme": "dark"},
    )
    assert saved.status_code == 200
    assert saved.json()["display_name"] == "Lee Viewer"
    assert saved.json()["locale"] == "ar"
    assert saved.json()["theme"] == "dark"

    reread = client.get("/api/settings", headers=headers)
    assert reread.json()["display_name"] == "Lee Viewer"
    assert reread.json()["locale"] == "ar"


def test_avatar_upload_rejects_unsupported_and_accepts_png(
    client: TestClient, user_account: UserAccount
) -> None:
    del user_account
    token = sign_in(client, "viewer.lee@example.com", USER_PASSWORD)
    headers = auth_header(token)

    refused = client.post(
        "/api/settings/avatar",
        headers=headers,
        files={"file": ("notes.txt", BytesIO(b"hello"), "text/plain")},
    )
    assert refused.status_code == 422
    assert refused.json()["details"]["avatar"] == "unsupported_type"

    accepted = client.post(
        "/api/settings/avatar",
        headers=headers,
        files={"file": ("face.png", BytesIO(MINIMAL_PNG), "image/png")},
    )
    assert accepted.status_code == 200
    assert accepted.json()["has_avatar"] is True

    image = client.get("/api/settings/avatar", headers=headers)
    assert image.status_code == 200
    assert image.content.startswith(b"\x89PNG")


def test_unauthenticated_settings_are_rejected(client: TestClient) -> None:
    assert client.get("/api/settings").status_code == 401
