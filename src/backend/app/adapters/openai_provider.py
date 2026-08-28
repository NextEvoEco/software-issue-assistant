"""OpenAI API adapter.

Configuration-driven only. T01 deliberately exposes no completion, embedding, or
extraction call: no feature code exists yet to invoke one, and the task boundary
forbids adding feature behavior here.
"""

from __future__ import annotations

from typing import Any

from openai import OpenAI

from app.core.config import Settings
from app.domain.health import ComponentHealth, HealthState

COMPONENT_NAME = "ai_provider"


class OpenAiProviderAdapter:
    """Isolates provider-specific behavior from every domain and service module."""

    def __init__(self, settings: Settings) -> None:
        self._api_key = settings.openai_api_key
        self._base_url = settings.openai_base_url
        self._client: Any | None = None

    @property
    def configured(self) -> bool:
        return bool(self._api_key)

    def client(self) -> Any:
        if not self._api_key:
            raise RuntimeError("OpenAI API key is not configured")
        if self._client is None:
            self._client = OpenAI(api_key=self._api_key, base_url=self._base_url)
        return self._client

    def check_health(self) -> ComponentHealth:
        if not self.configured:
            return ComponentHealth(
                COMPONENT_NAME,
                HealthState.NOT_CONFIGURED,
                "SIA_OPENAI_API_KEY is not set",
            )
        return ComponentHealth(COMPONENT_NAME, HealthState.READY, "api key present")
