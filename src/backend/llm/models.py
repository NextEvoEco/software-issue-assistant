from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class LLMProvider(StrEnum):
    OPENAI = "openai"
    CLAUDE = "claude"
    OLLAMA = "ollama"


STATIC_MODEL_DEFAULTS = {
    LLMProvider.OPENAI.value: {
        "generation": ["gpt-4.1", "gpt-4.1-mini", "o4-mini"],
        "embedding": ["text-embedding-3-large", "text-embedding-3-small"],
    },
    LLMProvider.CLAUDE.value: {
        "generation": ["claude-3-5-sonnet", "claude-3-5-haiku"],
        "embedding": [],
    },
    LLMProvider.OLLAMA.value: {
        "generation": ["llama3.1", "mistral"],
        "embedding": ["nomic-embed-text"],
    },
}


SECRET_ENV_NAMES = {
    LLMProvider.OPENAI.value: "OPENAI_API_KEY",
    LLMProvider.CLAUDE.value: "ANTHROPIC_API_KEY",
    LLMProvider.OLLAMA.value: "OLLAMA_BASE_URL",
}


@dataclass(frozen=True)
class LLMConfiguration:
    generation_provider: str
    generation_model: str
    embedding_provider: str
    embedding_model: str
    provider_base_urls: dict[str, str]
    admin_model_entries: dict[str, dict[str, list[str]]]


@dataclass(frozen=True)
class ProviderSecretState:
    provider: str
    env_name: str
    configured: bool
    mask: str | None


@dataclass(frozen=True)
class ModelList:
    provider: str
    purpose: str
    models: list[str]
    sources: dict[str, list[str]]
