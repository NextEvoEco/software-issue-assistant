"""ChromaDB vector retrieval adapter.

Collection schemas for evidence chunks belong to T05. Search query belongs to T06.
Embeddings are hashed locally so the adapter never downloads an embedding model.
"""

from __future__ import annotations

import hashlib
from collections.abc import Iterable
from typing import Any

import chromadb

from app.core.config import Settings
from app.domain.consultation import ScoredChunk, token_similarity
from app.domain.files import EvidenceChunk
from app.domain.health import ComponentHealth, HealthState

COMPONENT_NAME = "vector_index"
EVIDENCE_COLLECTION = "evidence_chunks"
EMBEDDING_DIM = 32


def hash_embedding(text: str) -> list[float]:
    digest = hashlib.sha256(text.encode("utf-8")).digest()
    return [((digest[index % len(digest)] / 255.0) * 2.0) - 1.0 for index in range(EMBEDDING_DIM)]


class HashEmbeddingFunction:
    """Deterministic stand-in so Chroma never pulls a default ONNX model."""

    def __call__(self, input: list[str]) -> list[list[float]]:
        return [hash_embedding(item) for item in input]

    def name(self) -> str:
        return "sia-hash"

    def is_legacy(self) -> bool:
        return False

    def get_config(self) -> dict[str, str]:
        return {"name": self.name()}

    @staticmethod
    def build_from_config(_config: dict[str, str]) -> HashEmbeddingFunction:
        return HashEmbeddingFunction()


class ChromaVectorIndexAdapter:
    """Local-first vector store boundary. No external vector service is used."""

    def __init__(self, settings: Settings) -> None:
        self._path = settings.vector_store_path
        self._client: Any | None = None
        self._embeddings = HashEmbeddingFunction()

    def connect(self) -> None:
        if self._client is None:
            self._path.mkdir(parents=True, exist_ok=True)
            self._client = chromadb.PersistentClient(path=str(self._path))

    def collection_names(self) -> tuple[str, ...]:
        self.connect()
        assert self._client is not None
        return tuple(collection.name for collection in self._client.list_collections())

    def upsert_chunks(self, chunks: Iterable[EvidenceChunk]) -> None:
        items = tuple(chunks)
        if not items:
            return
        collection = self._collection()
        collection.upsert(
            ids=[chunk.vector_id or chunk.id for chunk in items],
            embeddings=[hash_embedding(chunk.text) for chunk in items],
            documents=[chunk.text for chunk in items],
            metadatas=[
                {
                    "file_id": chunk.file_id,
                    "source_file": chunk.source_file,
                    "location": chunk.location,
                    "fields": ",".join(chunk.fields),
                }
                for chunk in items
            ],
        )

    def delete_by_file(self, file_id: str) -> None:
        collection = self._collection()
        existing = collection.get(where={"file_id": file_id})
        ids = existing.get("ids") or []
        if ids:
            collection.delete(ids=ids)

    def query(self, text: str, *, limit: int = 8) -> tuple[ScoredChunk, ...]:
        collection = self._collection()
        payload = collection.get(include=["documents", "metadatas"])
        ids = payload.get("ids") or []
        documents = payload.get("documents") or []
        metadatas = payload.get("metadatas") or []
        scored: list[ScoredChunk] = []
        for index, doc_id in enumerate(ids):
            document = documents[index] if index < len(documents) else ""
            meta = metadatas[index] if index < len(metadatas) else {}
            similarity = token_similarity(text, document or "")
            if similarity <= 0:
                continue
            fields = tuple(part for part in str(meta.get("fields") or "").split(",") if part)
            chunk = EvidenceChunk(
                id=str(doc_id),
                file_id=str(meta.get("file_id") or ""),
                fields=fields,
                text=document or "",
                source_file=str(meta.get("source_file") or ""),
                location=str(meta.get("location") or ""),
                vector_id=str(doc_id),
            )
            scored.append(ScoredChunk(chunk=chunk, similarity=similarity))
        scored.sort(key=lambda item: item.similarity, reverse=True)
        return tuple(scored[:limit])

    def check_health(self) -> ComponentHealth:
        try:
            self.connect()
        except Exception as error:  # noqa: BLE001 - adapter converts any client failure to state
            return ComponentHealth(COMPONENT_NAME, HealthState.UNAVAILABLE, str(error))
        return ComponentHealth(COMPONENT_NAME, HealthState.READY, str(self._path))

    def _collection(self) -> Any:
        self.connect()
        assert self._client is not None
        return self._client.get_or_create_collection(
            name=EVIDENCE_COLLECTION,
            metadata={"hnsw:space": "cosine"},
            embedding_function=self._embeddings,
        )
