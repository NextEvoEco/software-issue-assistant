"""Unit tests for audit logging sanitization and helpers."""

from __future__ import annotations

from app.services.audit_service import AuditAction, sanitize_details


def test_sanitize_details_strips_secrets() -> None:
    payload = {
        "email": "a@example.com",
        "password": "Secret!Pass1",
        "accessToken": "abc",
        "reason": "failed",
    }
    raw = sanitize_details(payload)
    assert raw is not None
    assert "password" not in raw
    assert "accessToken" not in raw
    assert "a@example.com" in raw
    assert "failed" in raw


def test_sanitize_details_none() -> None:
    assert sanitize_details(None) is None
    assert sanitize_details({}) is None


def test_audit_action_constants_cover_auth_events() -> None:
    expected = {
        "login_success",
        "login_failed",
        "login_locked",
        "login_unlocked",
        "password_changed",
        "password_reset_requested",
        "logout",
        "token_refresh",
    }
    assert {item.value for item in AuditAction} == expected
