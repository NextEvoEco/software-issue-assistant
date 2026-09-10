import os

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

os.environ.setdefault("JWT_SECRET", "test-secret-value-with-32-characters")

from app.core.config import Settings
from app.main import create_app


def make_client() -> TestClient:
    settings = Settings(
        jwt_secret="x" * 32,
        debug_error_routes=True,
    )
    return TestClient(create_app(settings))


def test_health_endpoint_returns_success_envelope():
    response = make_client().get("/api/health")

    assert response.status_code == 200
    assert response.json() == {
        "ok": True,
        "error": None,
        "data": {
            "status": "ok",
            "service": "Software Issue Assistant",
            "environment": "local",
        },
    }


def test_settings_require_jwt_secret():
    os.environ.pop("JWT_SECRET", None)
    with pytest.raises(ValidationError):
        Settings()
    os.environ["JWT_SECRET"] = "test-secret-value-with-32-characters"


@pytest.mark.parametrize(
    ("kind", "status_code", "code"),
    [
        ("authentication", 401, "authentication_failed"),
        ("authorization", 403, "authorization_failed"),
        ("processing", 500, "processing_failed"),
    ],
)
def test_error_envelope_shapes(kind: str, status_code: int, code: str):
    response = make_client().get(f"/api/debug/error/{kind}")

    assert response.status_code == status_code
    payload = response.json()
    assert payload["ok"] is False
    assert payload["data"] is None
    assert payload["error"]["code"] == code
    assert isinstance(payload["error"]["message"], str)


def test_validation_error_uses_shared_error_shape():
    response = make_client().get("/api/debug/validation/not-an-int")

    assert response.status_code == 422
    payload = response.json()
    assert payload["ok"] is False
    assert payload["data"] is None
    assert payload["error"]["code"] == "validation_failed"


def test_csp_font_src_header_matches_cas_contract():
    response = make_client().get("/api/health")

    policy = response.headers["content-security-policy"]
    assert policy == "font-src 'self' https://fonts.googleapis.com https://fonts.gstatic.com"
    assert "*" not in policy
    assert "'self'" in policy
    assert "https://fonts.googleapis.com" in policy
    assert "https://fonts.gstatic.com" in policy
