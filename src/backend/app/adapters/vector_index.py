"""ChromaDB vector retrieval adapter.

Opens a collection-agnostic, on-disk client. Collection schemas belong to T05 and T06.
"""

from __future__ import annotations

from typing import Any

import chromadb

from app.core.config import Settings
from app.domain.health import ComponentHealth, HealthState

COMPONENT_NAME = "vector_index"


class ChromaVectorIndexAdapter:
    """Local-first vector store boundary. No external vector service is used."""

    def __init__(self, settings: Settings) -> None:
        self._path = settings.vector_store_path
        self._client: Any | None = None

    def connect(self) -> None:
        if self._client is None:
            self._path.mkdir(parents=True, exist_ok=True)
            self._client = chromadb.PersistentClient(path=str(self._path))

    def collection_names(self) -> tuple[str, ...]:
        self.connect()
        assert self._client is not None
        return tuple(collection.name for collection in self._client.list_collections())

    def check_health(self) -> ComponentHealth:
        try:
            self.connect()
        except Exception as error:  # noqa: BLE001 - adapter converts any client failure to state
            return ComponentHealth(COMPONENT_NAME, HealthState.UNAVAILABLE, str(error))
        return ComponentHealth(COMPONENT_NAME, HealthState.READY, str(self._path))
