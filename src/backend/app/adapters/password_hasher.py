"""bcrypt password hashing adapter.

The only module in the codebase permitted to see a plaintext password, and it never
returns, stores, or logs one (`FR-AUTH-005`, `NFR-SEC-002`).
"""

from __future__ import annotations

import bcrypt

# bcrypt truncates at 72 bytes; rejecting longer input is safer than silently ignoring
# the tail, which would make two different passwords interchangeable.
MAX_PASSWORD_BYTES = 72


class BcryptPasswordHasher:
    def __init__(self, rounds: int = 12) -> None:
        self._rounds = rounds

    def hash(self, plaintext: str) -> str:
        encoded = self._encode(plaintext)
        return bcrypt.hashpw(encoded, bcrypt.gensalt(rounds=self._rounds)).decode("utf-8")

    def verify(self, plaintext: str, password_hash: str) -> bool:
        try:
            return bcrypt.checkpw(self._encode(plaintext), password_hash.encode("utf-8"))
        except (ValueError, TypeError):
            # A malformed stored hash must read as "does not match", never as an error
            # that leaks which accounts have unusable credentials.
            return False

    @staticmethod
    def _encode(plaintext: str) -> bytes:
        encoded = plaintext.encode("utf-8")
        if len(encoded) > MAX_PASSWORD_BYTES:
            raise ValueError(f"password exceeds {MAX_PASSWORD_BYTES} bytes")
        return encoded
