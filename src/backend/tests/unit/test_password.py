"""Unit tests for password hashing and validation."""

from __future__ import annotations

import time

import pytest

from app.core.security import (
    check_password_reuse,
    ensure_password_allowed,
    hash_password,
    validate_password_strength,
    verify_password,
)


STRONG_PASSWORD = "Str0ng!Passw0rd"


def test_hash_password_returns_bcrypt_hash() -> None:
    hashed = hash_password(STRONG_PASSWORD)
    assert hashed.startswith("$2")
    assert hashed != STRONG_PASSWORD


def test_verify_password_success_and_failure() -> None:
    hashed = hash_password(STRONG_PASSWORD)
    assert verify_password(STRONG_PASSWORD, hashed) is True
    assert verify_password("WrongPassword1!", hashed) is False
    assert verify_password("", hashed) is False


def test_password_strength_accepts_valid_password() -> None:
    result = validate_password_strength(STRONG_PASSWORD)
    assert result.is_valid is True
    assert result.errors == ()


@pytest.mark.parametrize(
    ("password", "fragment"),
    [
        ("Short1!", "at least"),
        ("alllowercase1!", "uppercase"),
        ("ALLUPPERCASE1!", "lowercase"),
        ("NoDigits!!!!!", "digit"),
        ("NoSpecialChar1", "special"),
    ],
)
def test_password_strength_rejects_weak_passwords(password: str, fragment: str) -> None:
    result = validate_password_strength(password)
    assert result.is_valid is False
    assert any(fragment in error.lower() for error in result.errors)


def test_password_reuse_detects_recent_password() -> None:
    history = [hash_password(STRONG_PASSWORD), hash_password("Another!Pass1")]
    assert check_password_reuse(STRONG_PASSWORD, history) is False
    assert check_password_reuse("BrandNew!Pass2", history) is True


def test_ensure_password_allowed_raises_on_reuse() -> None:
    history = [hash_password(STRONG_PASSWORD)]
    with pytest.raises(ValueError, match="last 5 passwords"):
        ensure_password_allowed(STRONG_PASSWORD, history)


def test_hash_and_verify_performance() -> None:
    start = time.perf_counter()
    hashed = hash_password(STRONG_PASSWORD)
    hash_ms = (time.perf_counter() - start) * 1000
    assert hash_ms < 500

    start = time.perf_counter()
    assert verify_password(STRONG_PASSWORD, hashed)
    verify_ms = (time.perf_counter() - start) * 1000
    # bcrypt verify cost tracks hash cost (~100-400ms at 12 rounds); keep under login budget
    assert verify_ms < 500
