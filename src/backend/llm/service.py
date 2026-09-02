from __future__ import annotations

from app.persistence import SQLiteRepository
from auth.authz import require_role
from auth.models import AuthenticatedUser
from llm.models import LLMConfiguration, LLMProvider, ModelList, STATIC_MODEL_DEFAULTS
from llm.providers import LLMAdminConfigAdapter, RuntimeAIAdapter, SharedProviderClient
from llm.secrets import EnvSecretReader


LLM_CONFIG_COLLECTION = "llm_configuration"
LLM_CONFIG_RECORD_ID = "global"
PURPOSES = {"generation", "embedding"}


class LLMConfigService:
    def __init__(
        self,
        repository: SQLiteRepository,
        secret_reader: EnvSecretReader | None = None,
        shared_client: SharedProviderClient | None = None,
    ) -> None:
        self.repository = repository
        self.secret_reader = secret_reader or EnvSecretReader()
        self.shared_client = shared_client or SharedProviderClient()
        self.admin_adapter = LLMAdminConfigAdapter(self.shared_client)
        self.runtime_adapter = RuntimeAIAdapter(self.shared_client)

    def get_configuration(self, requester: AuthenticatedUser) -> dict:
        require_role(requester, "admin")
        return self._configuration_response(self._load_or_default())

    def save_configuration(self, requester: AuthenticatedUser, configuration: LLMConfiguration) -> dict:
        require_role(requester, "admin")
        _validate_configuration(configuration)
        self.repository.upsert(LLM_CONFIG_COLLECTION, LLM_CONFIG_RECORD_ID, _encode_configuration(configuration))
        return self._configuration_response(configuration)

    def model_list(self, requester: AuthenticatedUser, provider: str, purpose: str) -> ModelList:
        require_role(requester, "admin")
        if provider not in {item.value for item in LLMProvider}:
            raise ValueError("Unsupported provider.")
        if purpose not in PURPOSES:
            raise ValueError("Unsupported model purpose.")
        configuration = self._load_or_default()
        static = STATIC_MODEL_DEFAULTS[provider][purpose]
        admin = configuration.admin_model_entries.get(provider, {}).get(purpose, [])
        discovered = self.admin_adapter.discover_models(provider, purpose)
        ollama_local = discovered if provider == LLMProvider.OLLAMA.value else []
        sources = {
            "static_defaults": static,
            "admin_entries": admin,
            "provider_discovery": discovered,
            "ollama_local_discovery": ollama_local,
        }
        merged = sorted({model for values in sources.values() for model in values})
        return ModelList(provider=provider, purpose=purpose, models=merged, sources=sources)

    def add_model(self, requester: AuthenticatedUser, provider: str, purpose: str, model_id: str) -> ModelList:
        require_role(requester, "admin")
        configuration = self._load_or_default()
        _validate_provider_and_purpose(provider, purpose)
        entries = {
            provider_name: {
                purpose_name: list(models)
                for purpose_name, models in provider_entries.items()
            }
            for provider_name, provider_entries in configuration.admin_model_entries.items()
        }
        entries.setdefault(provider, {}).setdefault(purpose, [])
        normalized_model_id = model_id.strip()
        if not normalized_model_id:
            raise ValueError("Model ID is required.")
        if normalized_model_id not in entries[provider][purpose]:
            entries[provider][purpose].append(normalized_model_id)
        next_config = LLMConfiguration(
            generation_provider=configuration.generation_provider,
            generation_model=configuration.generation_model,
            embedding_provider=configuration.embedding_provider,
            embedding_model=configuration.embedding_model,
            provider_base_urls=configuration.provider_base_urls,
            admin_model_entries=entries,
        )
        self.repository.upsert(LLM_CONFIG_COLLECTION, LLM_CONFIG_RECORD_ID, _encode_configuration(next_config))
        return self.model_list(requester, provider, purpose)

    def secret_states(self, requester: AuthenticatedUser) -> list[dict]:
        require_role(requester, "admin")
        return self.secret_reader.provider_secret_states()

    def active_configuration(self) -> LLMConfiguration:
        """Return the active configuration without an admin gate.

        Consumed by the connection/blocking determination, which must be readable by any
        authenticated workflow (upload/search) rather than admins only.
        """
        return self._load_or_default()

    def _configuration_response(self, configuration: LLMConfiguration) -> dict:
        return {
            "configuration": _encode_configuration(configuration),
            "providers": [provider.value for provider in LLMProvider],
            "secrets": self.secret_reader.provider_secret_states(),
            "runtime_adapter_providers": self.runtime_adapter.provider_names(),
        }

    def _load_or_default(self) -> LLMConfiguration:
        record = self.repository.get(LLM_CONFIG_COLLECTION, LLM_CONFIG_RECORD_ID)
        if record is not None:
            return _decode_configuration(record.payload)
        return LLMConfiguration(
            generation_provider=LLMProvider.OPENAI.value,
            generation_model="gpt-4.1",
            embedding_provider=LLMProvider.OPENAI.value,
            embedding_model="text-embedding-3-large",
            provider_base_urls={
                LLMProvider.OPENAI.value: "https://api.openai.com/v1",
                LLMProvider.CLAUDE.value: "https://api.anthropic.com",
                LLMProvider.OLLAMA.value: "http://localhost:11434",
            },
            admin_model_entries={},
        )


def _validate_configuration(configuration: LLMConfiguration) -> None:
    _validate_provider_and_purpose(configuration.generation_provider, "generation")
    _validate_provider_and_purpose(configuration.embedding_provider, "embedding")
    if not configuration.generation_model.strip():
        raise ValueError("Generation model is required.")
    if not configuration.embedding_model.strip():
        raise ValueError("Embedding model is required.")


def _validate_provider_and_purpose(provider: str, purpose: str) -> None:
    if provider not in {item.value for item in LLMProvider}:
        raise ValueError("Unsupported provider.")
    if purpose not in PURPOSES:
        raise ValueError("Unsupported model purpose.")


def _encode_configuration(configuration: LLMConfiguration) -> dict:
    return {
        "generation_provider": configuration.generation_provider,
        "generation_model": configuration.generation_model,
        "embedding_provider": configuration.embedding_provider,
        "embedding_model": configuration.embedding_model,
        "provider_base_urls": configuration.provider_base_urls,
        "admin_model_entries": configuration.admin_model_entries,
    }


def _decode_configuration(payload: dict) -> LLMConfiguration:
    return LLMConfiguration(
        generation_provider=payload["generation_provider"],
        generation_model=payload["generation_model"],
        embedding_provider=payload["embedding_provider"],
        embedding_model=payload["embedding_model"],
        provider_base_urls=payload.get("provider_base_urls", {}),
        admin_model_entries=payload.get("admin_model_entries", {}),
    )
