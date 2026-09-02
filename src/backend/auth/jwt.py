from __future__ import annotations

import base64
import hashlib
import hmac
import json
from datetime import UTC, datetime, timedelta
from typing import Any


class JWTError(ValueError):
    pass


class JWTService:
    def __init__(self, secret: str, expiration_minutes: int = 60) -> None:
        self.secret = secret.encode("utf-8")
        self.expiration_minutes = expiration_minutes

    def issue(self, subject: str, claims: dict[str, Any] | None = None) -> str:
        now = datetime.now(UTC)
        payload = {
            "sub": subject,
            "iat": int(now.timestamp()),
            "exp": int((now + timedelta(minutes=self.expiration_minutes)).timestamp()),
            **(claims or {}),
        }
        header = {"alg": "HS256", "typ": "JWT"}
        signing_input = ".".join([_encode_json(header), _encode_json(payload)])
        signature = _sign(signing_input, self.secret)
        return f"{signing_input}.{signature}"

    def validate(self, token: str) -> dict[str, Any]:
        parts = token.split(".")
        if len(parts) != 3:
            raise JWTError("Invalid token format.")

        signing_input = ".".join(parts[:2])
        expected_signature = _sign(signing_input, self.secret)
        if not hmac.compare_digest(parts[2], expected_signature):
            raise JWTError("Invalid token signature.")

        payload = _decode_json(parts[1])
        expires_at = payload.get("exp")
        if not isinstance(expires_at, int):
            raise JWTError("Token expiration is missing.")
        if datetime.now(UTC).timestamp() >= expires_at:
            raise JWTError("Token has expired.")
        return payload


def _encode_json(value: dict[str, Any]) -> str:
    payload = json.dumps(value, separators=(",", ":"), sort_keys=True).encode("utf-8")
    return _base64url(payload)


def _decode_json(value: str) -> dict[str, Any]:
    padded = value + "=" * (-len(value) % 4)
    try:
        return json.loads(base64.urlsafe_b64decode(padded.encode("ascii")))
    except (ValueError, json.JSONDecodeError) as exc:
        raise JWTError("Invalid token payload.") from exc


def _sign(signing_input: str, secret: bytes) -> str:
    digest = hmac.new(secret, signing_input.encode("ascii"), hashlib.sha256).digest()
    return _base64url(digest)


def _base64url(value: bytes) -> str:
    return base64.urlsafe_b64encode(value).rstrip(b"=").decode("ascii")

