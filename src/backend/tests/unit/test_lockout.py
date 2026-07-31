"""Unit tests for account lockout helpers."""

from __future__ import annotations

from datetime import timedelta

from app.core.config import get_settings
from app.models.base import utcnow
from app.models.user import User


def test_failed_login_count_and_lock_fields() -> None:
    settings = get_settings()
    user = User(
        email="lock@example.com",
        display_name="Lock",
        password_hash="x",
        failed_login_attempts=0,
        locked=False,
    )
    user.failed_login_attempts = settings.login_max_attempts
    user.locked = True
    user.locked_until = utcnow() + timedelta(minutes=settings.login_lockout_minutes)
    assert user.is_currently_locked() is True
    assert user.failed_login_attempts == 5


def test_account_lockout_expires() -> None:
    user = User(
        email="unlock@example.com",
        display_name="Unlock",
        password_hash="x",
        locked=True,
        locked_until=utcnow() - timedelta(minutes=1),
    )
    assert user.is_currently_locked() is False


def test_manual_unlock_clears_state() -> None:
    user = User(
        email="manual@example.com",
        display_name="Manual",
        password_hash="x",
        locked=True,
        locked_until=utcnow() + timedelta(minutes=15),
        failed_login_attempts=5,
    )
    user.locked = False
    user.locked_until = None
    user.failed_login_attempts = 0
    assert user.is_currently_locked() is False
    assert user.failed_login_attempts == 0
