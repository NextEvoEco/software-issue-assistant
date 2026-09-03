from __future__ import annotations

import uuid
from datetime import UTC, datetime

from app.persistence import SQLiteRepository
from app.retrieval import ChromaVectorStore, SourceReference, VectorDocument
from auth.models import AuthenticatedUser
from feedback.models import NEW_ISSUES_COLLECTION
from files.pipeline import ALL_FIELDS, FRAGMENTS_COLLECTION, RAG_CATEGORIES, Embedder, HashingEmbedder

# New Issue records are fixed to the "Issue" upload document type (FR-FEEDBACK-006); they must not
# carry type/severity/status/source fields.
ISSUE_DOCUMENT_TYPE = "issue"


class IssueNotFoundError(ValueError):
    pass


class NewIssueService:
    """New Issue creation & enrichment (t20).

    Captures a New Issue from a Problem Trace answer: the 15 RAG fields (3 categories) plus the
    source query, related answer, and linked evidence. Records use the `Issue` document type and do
    not require type/severity/status/source. A validated issue is enriched into retrievable evidence
    by indexing its fields into the shared vector store (reusing the t13 fragment model).
    """

    def __init__(
        self,
        repository: SQLiteRepository,
        vector_store: ChromaVectorStore | None = None,
        embedder: Embedder | None = None,
    ) -> None:
        self.repository = repository
        self.vector_store = vector_store
        self.embedder = embedder or HashingEmbedder()

    def create(
        self,
        requester: AuthenticatedUser,
        *,
        source_query: str,
        related_answer: str,
        evidence_refs: list[str] | None = None,
        fields: dict[str, str],
    ) -> dict:
        unknown = [name for name in fields if name not in ALL_FIELDS]
        if unknown:
            raise ValueError(f"Unknown Problem Trace fields: {', '.join(unknown)}.")

        issue_id = str(uuid.uuid4())
        record = {
            "issue_id": issue_id,
            "document_type": ISSUE_DOCUMENT_TYPE,
            "source_query": source_query,
            "related_answer": related_answer,
            "evidence_refs": evidence_refs or [],
            "fields": {name: value for name, value in fields.items() if value and value.strip()},
            "creator_id": requester.user_id,
            "creator_email": requester.email,
            "status": "open",
            "enriched": False,
            "created_at": datetime.now(UTC).isoformat(),
        }
        self.repository.upsert(NEW_ISSUES_COLLECTION, issue_id, record)
        return record

    def list_issues(
        self,
        requester: AuthenticatedUser,
        *,
        creator: str | None = None,
        status: str | None = None,
        field: str | None = None,
        query: str | None = None,
    ) -> dict:
        records = [record.payload for record in self.repository.list(NEW_ISSUES_COLLECTION)]

        filtered = records
        if creator:
            filtered = [item for item in filtered if item.get("creator_email") == creator]
        if status:
            filtered = [item for item in filtered if item.get("status") == status]
        if field:
            filtered = [item for item in filtered if field in item.get("fields", {})]
        if query:
            needle = query.lower()
            filtered = [item for item in filtered if needle in item.get("source_query", "").lower()]

        open_count = sum(1 for item in records if item.get("status") == "open")
        fields_captured = sum(len(item.get("fields", {})) for item in records)

        return {
            "open_count": open_count,
            "fields_captured": fields_captured,
            "issues": [self._summary(item) for item in sorted(filtered, key=lambda i: i.get("created_at") or "", reverse=True)],
        }

    def detail(self, requester: AuthenticatedUser, issue_id: str) -> dict:
        record = self._require(issue_id)
        return {
            "issue_id": record["issue_id"],
            "document_type": record["document_type"],
            "source_query": record["source_query"],
            "related_answer": record["related_answer"],
            "evidence_refs": record.get("evidence_refs", []),
            "status": record.get("status"),
            "enriched": record.get("enriched", False),
            "coverage": self._coverage(set(record.get("fields", {}))),
            "fields": record.get("fields", {}),
        }

    def enrich(self, requester: AuthenticatedUser, issue_id: str) -> dict:
        record = self._require(issue_id)
        indexed = 0
        for field_name, value in record.get("fields", {}).items():
            chunk_id = f"{issue_id}:{field_name}"
            self.repository.upsert(
                FRAGMENTS_COLLECTION,
                chunk_id,
                {
                    "source_file_id": issue_id,
                    "chunk_id": chunk_id,
                    "field_name": field_name,
                    "text": value,
                },
            )
            if self.vector_store is not None:
                self.vector_store.add_document(
                    VectorDocument(
                        document_id=chunk_id,
                        text=value,
                        embedding=self.embedder.embed(value),
                        source=SourceReference(source_file_id=issue_id, chunk_id=chunk_id, field_name=field_name),
                    )
                )
            indexed += 1
        record["enriched"] = True
        record["status"] = "enriched"
        self.repository.upsert(NEW_ISSUES_COLLECTION, issue_id, record)
        return {"issue_id": issue_id, "enriched": True, "indexed_fields": indexed}

    def _require(self, issue_id: str) -> dict:
        record = self.repository.get(NEW_ISSUES_COLLECTION, issue_id)
        if record is None:
            raise IssueNotFoundError("New Issue not found.")
        return dict(record.payload)

    @staticmethod
    def _summary(record: dict) -> dict:
        return {
            "issue_id": record["issue_id"],
            "document_type": record["document_type"],
            "source_query": record.get("source_query"),
            "creator_email": record.get("creator_email"),
            "status": record.get("status"),
            "fields_captured": len(record.get("fields", {})),
        }

    @staticmethod
    def _coverage(covered_fields: set[str]) -> dict:
        categories = {}
        for category, fields in RAG_CATEGORIES.items():
            categories[category] = {
                "covered": sum(1 for name in fields if name in covered_fields),
                "fields": [{"name": name, "covered": name in covered_fields} for name in fields],
            }
        return {"total": len(ALL_FIELDS), "covered": len(covered_fields & set(ALL_FIELDS)), "categories": categories}
