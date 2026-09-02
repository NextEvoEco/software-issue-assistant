from __future__ import annotations

import uuid
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Protocol

from app.persistence import SQLiteRepository
from auth.authz import require_role
from auth.models import AuthenticatedUser
from llm.models import SECRET_ENV_NAMES
from llm.secrets import EnvSecretReader
from llm.service import LLMConfigService

RUNTIME_STATE_COLLECTION = "llm_runtime_connection"


class LLMConnectionError(RuntimeError):
    pass


class LLMConnectionProbe(Protocol):
    def check(self, provider: str, model: str, base_url: str | None, secret: str | None) -> None:
        """Probe the provider. Raise LLMConnectionError on failure."""


class StandardLLMConnectionProbe:
    """Default probe boundary.

    Real provider reachability is performed through the provider client; this default treats a
    missing secret as an immediate failure and is optimistic otherwise. It never returns or logs
    secret plaintext.
    """

    def check(self, provider: str, model: str, base_url: str | None, secret: str | None) -> None:
        if not secret:
            raise LLMConnectionError(f"No secret configured for provider '{provider}'.")


@dataclass(frozen=True)
class ConnectionTestResult:
    ok: bool
    provider: str
    model: str
    purpose: str
    error: str | None = None


class LLMConnectionService:
    def __init__(
        self,
        repository: SQLiteRepository,
        config_service: LLMConfigService,
        secret_reader: EnvSecretReader | None = None,
        probe: LLMConnectionProbe | None = None,
    ) -> None:
        self.repository = repository
        self.config_service = config_service
        self.secret_reader = secret_reader or EnvSecretReader()
        self.probe = probe or StandardLLMConnectionProbe()

    def test_connection(self, requester: AuthenticatedUser, purpose: str = "generation") -> ConnectionTestResult:
        require_role(requester, "admin")
        if purpose not in {"generation", "embedding"}:
            raise ValueError("Unsupported model purpose.")
        config = self.config_service.active_configuration()
        provider = config.generation_provider if purpose == "generation" else config.embedding_provider
        model = config.generation_model if purpose == "generation" else config.embedding_model
        secret = self.secret_reader.get(SECRET_ENV_NAMES[provider])
        base_url = config.provider_base_urls.get(provider)
        try:
            self.probe.check(provider, model, base_url, secret)
        except Exception as exc:  # noqa: BLE001 - probe boundary normalizes provider errors.
            # Diagnostic only: the result is NOT persisted as configure state.
            return ConnectionTestResult(False, provider, model, purpose, str(exc))
        return ConnectionTestResult(True, provider, model, purpose)

    def record_runtime_state(self, *, provider: str, model: str, ok: bool, error: str | None = None) -> dict:
        record = {
            "provider": provider,
            "model": model,
            "ok": ok,
            "error": error,
            "timestamp": datetime.now(UTC).isoformat(),
        }
        self.repository.upsert(RUNTIME_STATE_COLLECTION, str(uuid.uuid4()), record)
        return record

    def runtime_states(self, requester: AuthenticatedUser) -> list[dict]:
        require_role(requester, "admin")
        return [
            record.payload
            for record in sorted(
                self.repository.list(RUNTIME_STATE_COLLECTION),
                key=lambda item: item.payload["timestamp"],
                reverse=True,
            )
        ]

    def blocking_status(self) -> dict:
        """Centralized blocked/unblocked determination shared by upload/search workflows.

        Determination basis (BA-LLM-001, CAS-CON-007): active provider/model configured, `.env`
        provider secret readable, and the latest runtime connection state. It must not rely solely
        on historical test-connection results.
        """
        config = self.config_service.active_configuration()
        reasons: list[str] = []

        if not config.generation_model.strip() or not config.embedding_model.strip():
            reasons.append("Generation and embedding models are not both configured.")

        generation_secret = self.secret_reader.get(SECRET_ENV_NAMES[config.generation_provider])
        if not generation_secret:
            reasons.append(
                f"Provider secret for '{config.generation_provider}' is not configured in .env."
            )

        latest = self._latest_runtime_state()
        if latest is not None and not latest["ok"]:
            reasons.append("The most recent runtime connection to the active provider failed.")

        blocked = bool(reasons)
        return {
            "blocked": blocked,
            "reasons": reasons,
            "active_generation_provider": config.generation_provider,
            "active_embedding_provider": config.embedding_provider,
            "contact_admin": "Contact an administrator to complete LLM configuration." if blocked else None,
        }

    def _latest_runtime_state(self) -> dict | None:
        records = self.repository.list(RUNTIME_STATE_COLLECTION)
        if not records:
            return None
        latest = max(records, key=lambda item: item.payload["timestamp"])
        return latest.payload
