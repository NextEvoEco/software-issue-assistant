from __future__ import annotations

import hashlib
from dataclasses import dataclass
from typing import Protocol

from app.persistence import SQLiteRepository
from app.retrieval import ChromaVectorStore, SourceReference, VectorDocument
from auth.models import AuthenticatedUser
from files.models import UploadStage
from files.service import UPLOAD_QUEUE_COLLECTION, WorkflowBlockedError
from llm.connection import LLMConnectionService

FRAGMENTS_COLLECTION = "problem_trace_fragments"

# 15 Problem Trace RAG fields grouped into the three fixed categories.
RAG_CATEGORIES: dict[str, list[str]] = {
    "problem_profile": [
        "problem_description",
        "observed_symptoms",
        "problem_determination_method",
        "special_environment",
        "dependencies",
    ],
    "cause_scope": [
        "suspected_cause",
        "confirmed_cause",
        "affected_version",
        "impact",
        "missing_information",
    ],
    "resolution": [
        "solution",
        "workaround",
        "verification",
        "fixed_version",
        "decision",
    ],
}
ALL_FIELDS = [field for fields in RAG_CATEGORIES.values() for field in fields]

# Labels understood by the heuristic extractor (label prefix -> RAG field).
LABEL_TO_FIELD = {
    "problem": "problem_description",
    "problem description": "problem_description",
    "symptom": "observed_symptoms",
    "symptoms": "observed_symptoms",
    "observed symptoms": "observed_symptoms",
    "determination": "problem_determination_method",
    "problem determination": "problem_determination_method",
    "environment": "special_environment",
    "special environment": "special_environment",
    "dependency": "dependencies",
    "dependencies": "dependencies",
    "suspected cause": "suspected_cause",
    "confirmed cause": "confirmed_cause",
    "root cause": "confirmed_cause",
    "affected version": "affected_version",
    "impact": "impact",
    "missing information": "missing_information",
    "solution": "solution",
    "workaround": "workaround",
    "verification": "verification",
    "fixed version": "fixed_version",
    "decision": "decision",
}


class UnsupportedContentError(ValueError):
    pass


class EvidenceExtractor(Protocol):
    def extract(self, content: str, document_type: str) -> dict[str, str]:
        """Return a mapping of RAG field name -> extracted value for covered fields."""


class HeuristicExtractor:
    """Deterministic label-based extractor.

    Maps `Label: value` lines to RAG fields. The runtime AI adapter (t09) performs richer
    extraction in production; this default keeps the pipeline usable and testable offline.
    """

    def extract(self, content: str, document_type: str) -> dict[str, str]:
        fields: dict[str, str] = {}
        for raw_line in content.splitlines():
            line = raw_line.strip()
            if ":" not in line:
                continue
            label, value = line.split(":", 1)
            field = LABEL_TO_FIELD.get(label.strip().lower())
            if field and value.strip():
                fields[field] = value.strip()
        return fields


class Embedder(Protocol):
    def embed(self, text: str) -> list[float]:
        ...


class HashingEmbedder:
    """Deterministic bag-of-tokens embedding (offline placeholder for the embedding model)."""

    def __init__(self, dimensions: int = 16) -> None:
        self.dimensions = dimensions

    def embed(self, text: str) -> list[float]:
        vector = [0.0] * self.dimensions
        for token in text.lower().split():
            digest = hashlib.sha256(token.encode("utf-8")).digest()
            index = digest[0] % self.dimensions
            vector[index] += 1.0
        return vector


@dataclass(frozen=True)
class FieldCoverage:
    total: int
    covered: int
    categories: dict[str, dict]


class ProcessingService:
    """Upload processing & indexing pipeline (t13).

    Advances a queue item through Parsing -> Indexing -> Ready, decomposes content into evidence
    chunks mapped to the 15 RAG fields, indexes them into the vector store with stable source
    references, and computes RAG field coverage. Honors the centralized LLM blocking (t10).
    """

    def __init__(
        self,
        repository: SQLiteRepository,
        vector_store: ChromaVectorStore | None = None,
        connection_service: LLMConnectionService | None = None,
        extractor: EvidenceExtractor | None = None,
        embedder: Embedder | None = None,
    ) -> None:
        self.repository = repository
        self.vector_store = vector_store or ChromaVectorStore()
        self.connection_service = connection_service
        self.extractor = extractor or HeuristicExtractor()
        self.embedder = embedder or HashingEmbedder()

    def process(self, requester: AuthenticatedUser, item_id: str, content: str) -> FieldCoverage:
        self._require_unblocked()
        record = self.repository.get(UPLOAD_QUEUE_COLLECTION, item_id)
        if record is None:
            raise ValueError("Queue item not found.")
        payload = dict(record.payload)

        self._set_stage(item_id, payload, UploadStage.PARSING.value)

        if not content.strip():
            payload["error"] = "Unsupported or image-only document: no extractable text."
            self._set_stage(item_id, payload, UploadStage.ERROR.value)
            raise UnsupportedContentError(payload["error"])

        extracted = self.extractor.extract(content, payload["document_type"])

        self._set_stage(item_id, payload, UploadStage.INDEXING.value)
        for chunk_index, (field, value) in enumerate(extracted.items()):
            chunk_id = f"{item_id}:{field}"
            self.repository.upsert(
                FRAGMENTS_COLLECTION,
                chunk_id,
                {
                    "source_file_id": item_id,
                    "chunk_id": chunk_id,
                    "field_name": field,
                    "text": value,
                },
            )
            self.vector_store.add_document(
                VectorDocument(
                    document_id=chunk_id,
                    text=value,
                    embedding=self.embedder.embed(value),
                    source=SourceReference(source_file_id=item_id, chunk_id=chunk_id, field_name=field),
                )
            )

        coverage = self._coverage(set(extracted))
        payload["stage"] = UploadStage.READY.value
        payload["progress"] = 100
        payload["parsed_fields"] = coverage.covered
        payload["coverage"] = coverage.categories
        payload["error"] = None
        self.repository.upsert(UPLOAD_QUEUE_COLLECTION, item_id, payload)
        return coverage

    def coverage_for(self, item_id: str) -> FieldCoverage:
        covered = {
            record.payload["field_name"]
            for record in self.repository.list(FRAGMENTS_COLLECTION)
            if record.payload["source_file_id"] == item_id
        }
        return self._coverage(covered)

    def _coverage(self, covered_fields: set[str]) -> FieldCoverage:
        categories: dict[str, dict] = {}
        for category, fields in RAG_CATEGORIES.items():
            categories[category] = {
                "covered": sum(1 for field in fields if field in covered_fields),
                "fields": [{"name": field, "covered": field in covered_fields} for field in fields],
            }
        return FieldCoverage(
            total=len(ALL_FIELDS),
            covered=len(covered_fields & set(ALL_FIELDS)),
            categories=categories,
        )

    def _set_stage(self, item_id: str, payload: dict, stage: str) -> None:
        payload["stage"] = stage
        self.repository.upsert(UPLOAD_QUEUE_COLLECTION, item_id, payload)

    def _require_unblocked(self) -> None:
        if self.connection_service is None:
            return
        status = self.connection_service.blocking_status()
        if status["blocked"]:
            raise WorkflowBlockedError(status["reasons"])
