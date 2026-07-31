"""Unit tests for in-memory rate limiter."""

import pytest
from fastapi import HTTPException

from app.core.rate_limit import InMemoryRateLimiter, parse_limit


def test_parse_limit_variants() -> None:
    assert parse_limit("5/15minutes") == (5, 900)
    assert parse_limit("3/hour") == (3, 3600)
    assert parse_limit("100/minute") == (100, 60)


def test_rate_limiter_blocks_after_threshold() -> None:
    limiter = InMemoryRateLimiter()
    for _ in range(3):
        limiter.hit("k", limit=3, window_seconds=60)
    with pytest.raises(HTTPException) as exc:
        limiter.hit("k", limit=3, window_seconds=60)
    assert exc.value.status_code == 429
