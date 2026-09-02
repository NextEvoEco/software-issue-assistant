import pytest

from app.persistence import (
    ConversationTranscriptPersistenceError,
    SQLiteDatabase,
    SQLiteRepository,
)
from app.retrieval import (
    ChromaVectorStore,
    InMemoryVectorBackend,
    SourceReference,
    VectorDocument,
)


def test_sqlite_repository_supports_crud_through_abstraction(tmp_path):
    repository = SQLiteRepository(SQLiteDatabase(tmp_path / "app.db"))

    created = repository.upsert(
        "users",
        "user-1",
        {"email": "admin@example.com", "role": "admin"},
    )
    updated = repository.upsert(
        "users",
        "user-1",
        {"email": "admin@example.com", "role": "user"},
    )

    assert created.collection == "users"
    assert updated.created_at == created.created_at
    assert repository.get("users", "user-1").payload == {
        "email": "admin@example.com",
        "role": "user",
    }
    assert [record.record_id for record in repository.list("users")] == ["user-1"]
    assert repository.delete("users", "user-1") is True
    assert repository.get("users", "user-1") is None


@pytest.mark.parametrize(
    "collection",
    ["conversation", "conversation_transcripts", "transcript"],
)
def test_repository_blocks_conversation_transcript_persistence(tmp_path, collection):
    repository = SQLiteRepository(SQLiteDatabase(tmp_path / "app.db"))

    with pytest.raises(ConversationTranscriptPersistenceError):
        repository.upsert(collection, "chat-1", {"messages": ["persist me"]})


def test_vector_store_queries_vectors_and_preserves_source_references():
    store = ChromaVectorStore(backend=InMemoryVectorBackend())
    source = SourceReference(
        source_file_id="file-1",
        chunk_id="chunk-1",
        field_name="confirmed_cause",
    )

    store.add_document(
        VectorDocument(
            document_id="doc-1",
            text="The dashboard slowed down because a cache index was missing.",
            embedding=[1.0, 0.0, 0.0],
            source=source,
        )
    )
    store.add_document(
        VectorDocument(
            document_id="doc-2",
            text="The workaround is to restart the worker.",
            embedding=[0.0, 1.0, 0.0],
            source=SourceReference(
                source_file_id="file-2",
                chunk_id="chunk-7",
                field_name="workaround",
            ),
        )
    )

    results = store.query([0.9, 0.1, 0.0], limit=1)

    assert len(results) == 1
    assert results[0].document_id == "doc-1"
    assert results[0].source == source
    assert results[0].score > 0.9

