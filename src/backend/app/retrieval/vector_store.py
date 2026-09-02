from __future__ import annotations

import math
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Protocol


@dataclass(frozen=True)
class SourceReference:
    source_file_id: str
    chunk_id: str
    field_name: str

    def as_metadata(self) -> dict[str, str]:
        return {
            "source_file_id": self.source_file_id,
            "chunk_id": self.chunk_id,
            "field_name": self.field_name,
        }


@dataclass(frozen=True)
class VectorDocument:
    document_id: str
    text: str
    embedding: list[float]
    source: SourceReference


@dataclass(frozen=True)
class VectorSearchResult:
    document_id: str
    text: str
    source: SourceReference
    score: float


class VectorBackend(Protocol):
    def add(self, document: VectorDocument) -> None:
        ...

    def query(self, embedding: list[float], limit: int) -> list[VectorSearchResult]:
        ...

    def delete(self, document_id: str) -> None:
        ...


class InMemoryVectorBackend:
    def __init__(self) -> None:
        self._documents: dict[str, VectorDocument] = {}

    def add(self, document: VectorDocument) -> None:
        self._documents[document.document_id] = document

    def delete(self, document_id: str) -> None:
        self._documents.pop(document_id, None)

    def query(self, embedding: list[float], limit: int) -> list[VectorSearchResult]:
        ranked = [
            VectorSearchResult(
                document_id=document.document_id,
                text=document.text,
                source=document.source,
                score=_cosine_similarity(embedding, document.embedding),
            )
            for document in self._documents.values()
        ]
        return sorted(ranked, key=lambda result: result.score, reverse=True)[:limit]


class ChromaVectorStore:
    """Vector retrieval adapter that preserves Problem Trace source references."""

    def __init__(
        self,
        collection_name: str = "problem_trace_fragments",
        persist_path: str | Path | None = None,
        backend: VectorBackend | None = None,
    ) -> None:
        self.collection_name = collection_name
        self._backend = backend or self._build_chroma_backend(collection_name, persist_path)

    def add_document(self, document: VectorDocument) -> None:
        self._backend.add(document)

    def delete_document(self, document_id: str) -> None:
        self._backend.delete(document_id)

    def query(self, embedding: list[float], limit: int = 5) -> list[VectorSearchResult]:
        return self._backend.query(embedding, limit)

    @staticmethod
    def _build_chroma_backend(collection_name: str, persist_path: str | Path | None) -> VectorBackend:
        try:
            import chromadb
        except ImportError:
            return InMemoryVectorBackend()

        return _ChromaBackend(chromadb, collection_name, persist_path)


class _ChromaBackend:
    def __init__(self, chromadb_module: Any, collection_name: str, persist_path: str | Path | None) -> None:
        if persist_path is None:
            self._client = chromadb_module.EphemeralClient()
        else:
            self._client = chromadb_module.PersistentClient(path=str(persist_path))
        self._collection = self._client.get_or_create_collection(collection_name)

    def add(self, document: VectorDocument) -> None:
        self._collection.upsert(
            ids=[document.document_id],
            documents=[document.text],
            embeddings=[document.embedding],
            metadatas=[document.source.as_metadata()],
        )

    def delete(self, document_id: str) -> None:
        self._collection.delete(ids=[document_id])

    def query(self, embedding: list[float], limit: int) -> list[VectorSearchResult]:
        result = self._collection.query(query_embeddings=[embedding], n_results=limit)
        ids = result.get("ids", [[]])[0]
        documents = result.get("documents", [[]])[0]
        metadatas = result.get("metadatas", [[]])[0]
        distances = result.get("distances", [[]])[0] if result.get("distances") else [0.0] * len(ids)

        return [
            VectorSearchResult(
                document_id=document_id,
                text=text,
                source=SourceReference(
                    source_file_id=metadata["source_file_id"],
                    chunk_id=metadata["chunk_id"],
                    field_name=metadata["field_name"],
                ),
                score=1.0 / (1.0 + distance),
            )
            for document_id, text, metadata, distance in zip(ids, documents, metadatas, distances, strict=True)
        ]


def _cosine_similarity(left: list[float], right: list[float]) -> float:
    if len(left) != len(right):
        raise ValueError("Embeddings must have the same dimension.")
    left_norm = math.sqrt(sum(value * value for value in left))
    right_norm = math.sqrt(sum(value * value for value in right))
    if left_norm == 0 or right_norm == 0:
        return 0.0
    return sum(a * b for a, b in zip(left, right, strict=True)) / (left_norm * right_norm)

