"""Password hashing, verification, and strength checks."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Iterable, Sequence

import bcrypt

from app.core.config import get_settings


SPECIAL_CHAR_PATTERN = re.compile(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>\/?`~]")


@dataclass(frozen=True)
class PasswordValidationResult:
    """Result of password strength validation."""

    is_valid: bool
    errors: tuple[str, ...]

    def raise_for_invalid(self) -> None:
        if not self.is_valid:
            raise ValueError("; ".join(self.errors))


def hash_password(password: str) -> str:
    """Hash a password with bcrypt using configured rounds."""
    settings = get_settings()
    rounds = settings.password_bcrypt_rounds
    if rounds < 10 or rounds > 12:
        rounds = 12
    salt = bcrypt.gensalt(rounds=rounds)
    hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Return True when the plain password matches the bcrypt hash."""
    if not plain_password or not hashed_password:
        return False
    try:
        return bcrypt.checkpw(
            plain_password.encode("utf-8"),
            hashed_password.encode("utf-8"),
        )
    except (ValueError, TypeError):
        return False


def validate_password_strength(password: str) -> PasswordValidationResult:
    """Validate password against configured complexity policy."""
    settings = get_settings()
    min_length = settings.password_min_length
    errors: list[str] = []

    if len(password) < min_length:
        errors.append(f"Password must be at least {min_length} characters long")
    if not re.search(r"[A-Z]", password):
        errors.append("Password must contain at least one uppercase letter")
    if not re.search(r"[a-z]", password):
        errors.append("Password must contain at least one lowercase letter")
    if not re.search(r"\d", password):
        errors.append("Password must contain at least one digit")
    if not SPECIAL_CHAR_PATTERN.search(password):
        errors.append("Password must contain at least one special character")

    return PasswordValidationResult(is_valid=not errors, errors=tuple(errors))


def check_password_reuse(
    new_password: str,
    password_history: Sequence[str] | Iterable[str],
) -> bool:
    """
    Return True when new_password is NOT present in history.

    `password_history` should contain the most recent password hashes
    (including the current password hash when changing passwords).
    """
    for previous_hash in password_history:
        if previous_hash and verify_password(new_password, previous_hash):
            return False
    return True


def ensure_password_allowed(
    new_password: str,
    password_history: Sequence[str] | Iterable[str] | None = None,
) -> None:
    """Raise ValueError when password fails strength or reuse checks."""
    result = validate_password_strength(new_password)
    result.raise_for_invalid()
    if password_history is not None and not check_password_reuse(
        new_password, password_history
    ):
        raise ValueError("Password must not match any of the last 5 passwords")
