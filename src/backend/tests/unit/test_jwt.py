"""Unit tests for JWT access and refresh tokens."""

from __future__ import annotations

import time
from datetime import timedelta

import pytest
from jwt import ExpiredSignatureError, InvalidTokenError

from app.core.security import (
    TOKEN_TYPE_ACCESS,
    TOKEN_TYPE_REFRESH,
    create_access_token,
    create_refresh_token,
    decode_token_payload,
    refresh_token_cookie_params,
    verify_token,
)


def _token_data() -> dict:
    return {
        "user_id": "user-123",
        "email": "user@example.com",
        "roles": ["admin", "user"],
    }


def test_create_access_token_contains_claims() -> None:
    token = create_access_token(_token_data())
    payload = verify_token(token, expected_type=TOKEN_TYPE_ACCESS)
    assert payload["sub"] == "user-123"
    assert payload["email"] == "user@example.com"
    assert payload["roles"] == ["admin", "user"]
    assert payload["type"] == TOKEN_TYPE_ACCESS
    assert "jti" in payload
    assert "exp" in payload


def test_create_refresh_token_type() -> None:
    token = create_refresh_token(_token_data())
    payload = verify_token(token, expected_type=TOKEN_TYPE_REFRESH)
    assert payload["type"] == TOKEN_TYPE_REFRESH
    assert payload["sub"] == "user-123"


def test_verify_token_rejects_wrong_type() -> None:
    token = create_access_token(_token_data())
    with pytest.raises(InvalidTokenError):
        verify_token(token, expected_type=TOKEN_TYPE_REFRESH)


def test_expired_token_rejected() -> None:
    token = create_access_token(_token_data(), expires_delta=timedelta(seconds=-1))
    with pytest.raises(ExpiredSignatureError):
        verify_token(token)


def test_invalid_token_rejected() -> None:
    with pytest.raises(InvalidTokenError):
        verify_token("not-a-valid-token")


def test_decode_token_payload_structure() -> None:
    token = create_access_token(_token_data())
    payload = decode_token_payload(token, expected_type=TOKEN_TYPE_ACCESS)
    assert payload.sub == "user-123"
    assert payload.email == "user@example.com"
    assert "admin" in payload.roles


def test_refresh_token_cookie_params_are_secure() -> None:
    params = refresh_token_cookie_params()
    assert params["httponly"] is True
    assert params["samesite"] == "strict"
    assert params["key"] == "refresh_token"


def test_token_create_and_verify_performance() -> None:
    start = time.perf_counter()
    token = create_access_token(_token_data())
    create_ms = (time.perf_counter() - start) * 1000
    assert create_ms < 50

    start = time.perf_counter()
    verify_token(token)
    verify_ms = (time.perf_counter() - start) * 1000
    assert verify_ms < 10
