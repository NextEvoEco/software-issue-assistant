from __future__ import annotations

from typing import Protocol

from llm.models import LLMProvider


class ProviderDiscovery(Protocol):
    def list_models(self, provider: str, purpose: str) -> list[str]:
        pass


class EmptyProviderDiscovery:
    def list_models(self, provider: str, purpose: str) -> list[str]:
        return []


class SharedProviderClient:
    def __init__(self, discovery: ProviderDiscovery | None = None) -> None:
        self.discovery = discovery or EmptyProviderDiscovery()

    def discover_models(self, provider: str, purpose: str) -> list[str]:
        if provider not in {item.value for item in LLMProvider}:
            raise ValueError(f"Unsupported provider: {provider}")
        if purpose not in {"generation", "embedding"}:
            raise ValueError(f"Unsupported model purpose: {purpose}")
        return self.discovery.list_models(provider, purpose)


class LLMAdminConfigAdapter:
    def __init__(self, client: SharedProviderClient) -> None:
        self.client = client

    def discover_models(self, provider: str, purpose: str) -> list[str]:
        return self.client.discover_models(provider, purpose)


class RuntimeAIAdapter:
    def __init__(self, client: SharedProviderClient) -> None:
        self.client = client

    def provider_names(self) -> list[str]:
        return [provider.value for provider in LLMProvider]
