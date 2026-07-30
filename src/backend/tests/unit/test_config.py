"""Config helper unit tests."""

from app.core.config import get_settings


def test_settings_cors_origin_list() -> None:
    settings = get_settings()
    assert "http://localhost:3000" in settings.cors_origin_list
    assert settings.is_development is True


def test_settings_auth_defaults() -> None:
    settings = get_settings()
    assert settings.access_token_expire_minutes == 15
    assert settings.refresh_token_expire_days == 7
    assert settings.login_max_attempts == 5
    assert settings.password_min_length == 12
