"""Vector indexing abstraction with in-memory fallback."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class VectorRecord:
    segment_id: str
    file_id: str
    owner_id: str
    content: str
    field_type: str
    processing_generation: int


class VectorIndexer(ABC):
    @abstractmethod
    async def index_segments(self, records: list[VectorRecord]) -> None:
        raise NotImplementedError

    @abstractmethod
    async def delete_for_file_generation(
        self,
        file_id: str,
        owner_id: str,
        processing_generation: int,
    ) -> None:
        raise NotImplementedError

    @abstractmethod
    async def search(
        self,
        *,
        owner_id: str,
        query: str,
        limit: int = 20,
    ) -> list[tuple[VectorRecord, float]]:
        raise NotImplementedError


class InMemoryVectorIndexer(VectorIndexer):
    def __init__(self) -> None:
        self._records: dict[str, VectorRecord] = {}

    async def index_segments(self, records: list[VectorRecord]) -> None:
        for record in records:
            self._records[record.segment_id] = record

    async def delete_for_file_generation(
        self,
        file_id: str,
        owner_id: str,
        processing_generation: int,
    ) -> None:
        to_delete = [
            key
            for key, record in self._records.items()
            if record.file_id == file_id
            and record.owner_id == owner_id
            and record.processing_generation == processing_generation
        ]
        for key in to_delete:
            self._records.pop(key, None)

    async def search(
        self,
        *,
        owner_id: str,
        query: str,
        limit: int = 20,
    ) -> list[tuple[VectorRecord, float]]:
        tokens = {token for token in query.lower().split() if len(token) > 1}
        scored: list[tuple[VectorRecord, float]] = []
        for record in self._records.values():
            if record.owner_id != owner_id:
                continue
            content_tokens = set(record.content.lower().split())
            if not tokens:
                score = 0.0
            else:
                overlap = tokens.intersection(content_tokens)
                score = len(overlap) / len(tokens)
                if record.field_type.replace("_", " ") in query.lower():
                    score = min(1.0, score + 0.15)
            if score > 0:
                scored.append((record, score))
        scored.sort(key=lambda item: item[1], reverse=True)
        return scored[:limit]

    def count_for_file(self, file_id: str) -> int:
        return sum(1 for record in self._records.values() if record.file_id == file_id)

    def list_for_owner(self, owner_id: str) -> list[VectorRecord]:
        return [record for record in self._records.values() if record.owner_id == owner_id]


_indexer: VectorIndexer = InMemoryVectorIndexer()


def get_vector_indexer() -> VectorIndexer:
    return _indexer


def set_vector_indexer(indexer: VectorIndexer) -> None:
    global _indexer
    _indexer = indexer
