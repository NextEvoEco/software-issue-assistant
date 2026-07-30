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

    def count_for_file(self, file_id: str) -> int:
        return sum(1 for record in self._records.values() if record.file_id == file_id)


_indexer: VectorIndexer = InMemoryVectorIndexer()


def get_vector_indexer() -> VectorIndexer:
    return _indexer


def set_vector_indexer(indexer: VectorIndexer) -> None:
    global _indexer
    _indexer = indexer
