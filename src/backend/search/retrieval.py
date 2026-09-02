from __future__ import annotations

from dataclasses import dataclass

from app.retrieval import ChromaVectorStore
from auth.models import AuthenticatedUser
from files.pipeline import Embedder, HashingEmbedder


@dataclass(frozen=True)
class RetrievedChunk:
    chunk_id: str
    source_file_id: str
    field_name: str
    text: str
    similarity: float


class RetrievalService:
    """Retrieval & matching (t16).

    Embeds the question plus clarification context and queries the vector store, returning
    relevance-ranked evidence chunks that retain source file / chunk / field references and a
    similarity score. Answer assembly (t17) consumes these results.
    """

    def __init__(
        self,
        vector_store: ChromaVectorStore | None = None,
        embedder: Embedder | None = None,
    ) -> None:
        self.vector_store = vector_store or ChromaVectorStore()
        self.embedder = embedder or HashingEmbedder()

    def retrieve(
        self,
        requester: AuthenticatedUser,
        *,
        query: str,
        limit: int = 5,
        min_similarity: float | None = None,
    ) -> list[RetrievedChunk]:
        embedding = self.embedder.embed(query)
        results = self.vector_store.query(embedding, limit=limit)
        chunks = [
            RetrievedChunk(
                chunk_id=result.source.chunk_id,
                source_file_id=result.source.source_file_id,
                field_name=result.source.field_name,
                text=result.text,
                similarity=round(result.score, 4),
            )
            for result in results
        ]
        if min_similarity is not None:
            chunks = [chunk for chunk in chunks if chunk.similarity >= min_similarity]
        return sorted(chunks, key=lambda chunk: chunk.similarity, reverse=True)
