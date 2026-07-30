"""Simple in-memory rate limiter compatible with FastAPI dependencies."""

from __future__ import annotations

import time
from collections import defaultdict, deque
from typing import Callable, Deque

from fastapi import HTTPException, Request, status


class InMemoryRateLimiter:
    def __init__(self) -> None:
        self._hits: dict[str, Deque[float]] = defaultdict(deque)

    def hit(self, key: str, limit: int, window_seconds: int) -> None:
        now = time.monotonic()
        bucket = self._hits[key]
        cutoff = now - window_seconds
        while bucket and bucket[0] < cutoff:
            bucket.popleft()
        if len(bucket) >= limit:
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="Rate limit exceeded",
            )
        bucket.append(now)


rate_limiter = InMemoryRateLimiter()


def parse_limit(spec: str) -> tuple[int, int]:
    """
    Parse strings like '5/15minutes', '3/hour', '100/minute'.
    Returns (max_requests, window_seconds).
    """
    count_str, period = spec.lower().split("/", 1)
    count = int(count_str)
    period = period.strip()
    if period.endswith("minutes") or period.endswith("minute"):
        digits = "".join(ch for ch in period if ch.isdigit())
        minutes = int(digits) if digits else 1
        return count, minutes * 60
    if period in {"hour", "hours"}:
        return count, 3600
    if period in {"minute", "minutes"}:
        return count, 60
    if period in {"second", "seconds"}:
        return count, 1
    raise ValueError(f"Unsupported rate limit spec: {spec}")


def rate_limit(spec: str) -> Callable:
    max_requests, window = parse_limit(spec)

    async def _dependency(request: Request) -> None:
        client = request.client.host if request.client else "unknown"
        key = f"{request.url.path}:{client}"
        rate_limiter.hit(key, max_requests, window)

    return _dependency
