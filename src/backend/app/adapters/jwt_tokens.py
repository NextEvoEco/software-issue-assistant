"""JWT session token adapter (`FR-AUTH-003`).

Keeps the whole session in the signed token so that a self-hosted deployment needs no
session store and no Redis (`CAS-CON-001` prohibits one).
"""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import Any

import jwt

from app.core.config import Settings
from app.domain.identity import AuthFailure, IdentityContext, SessionToken, UserRole

ALGORITHM = "HS256"


class SessionTokenError(Exception):
    """Raised when a token cannot be trusted. Carries the domain-visible reason."""

    def __init__(self, failure: AuthFailure) -> None:
        super().__init__(failure.value)
        self.failure = failure


class JwtSessionTokenCodec:
    def __init__(self, settings: Settings) -> None:
        self._secret = settings.session_secret
        self._ttl = timedelta(minutes=settings.session_ttl_minutes)
        self._issuer = settings.app_name

    def issue(self, identity: IdentityContext, *, now: datetime) -> SessionToken:
        expires_at = now + self._ttl
        payload: dict[str, Any] = {
            "sub": identity.user_id,
            "email": identity.email,
            "name": identity.display_name,
            "role": identity.role.value,
            "iss": self._issuer,
            "iat": int(now.timestamp()),
            "exp": int(expires_at.timestamp()),
        }
        return SessionToken(
            value=jwt.encode(payload, self._secret, algorithm=ALGORITHM),
            expires_at=expires_at,
        )

    def decode(self, token: str, *, now: datetime) -> IdentityContext:
        try:
            payload = jwt.decode(
                token,
                self._secret,
                algorithms=[ALGORITHM],
                issuer=self._issuer,
                # Expiry is checked below against the caller's clock instead of PyJWT's
                # wall clock, so the service has a single, injectable source of time.
                options={"require": ["exp", "sub", "role"], "verify_exp": False},
            )
        except jwt.InvalidTokenError as error:
            raise SessionTokenError(AuthFailure.SESSION_INVALID) from error

        if datetime.fromtimestamp(float(payload["exp"]), tz=UTC) <= now:
            raise SessionTokenError(AuthFailure.SESSION_EXPIRED)

        try:
            role = UserRole(payload["role"])
        except ValueError as error:
            raise SessionTokenError(AuthFailure.SESSION_INVALID) from error

        return IdentityContext(
            user_id=str(payload["sub"]),
            email=str(payload.get("email", "")),
            display_name=str(payload.get("name", "")),
            role=role,
        )
