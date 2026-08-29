"""STS-TC-INT-003 and file half of STS-TC-INT-006."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from io import BytesIO
from zipfile import ZIP_DEFLATED, ZipFile

from fastapi.testclient import TestClient

from app.adapters.document_parser import parse_document
from app.adapters.file_storage import LocalFileStorageAdapter
from app.adapters.vector_index import EVIDENCE_COLLECTION, ChromaVectorIndexAdapter
from app.api import dependencies
from app.core.config import Settings
from app.domain.audit import AuditEventType
from app.domain.files import TRACE_FIELD_IDS, DocumentType, FileLifecycle
from app.domain.identity import IdentityContext, UserAccount
from app.persistence.audit_repository import SqliteAuditRecorder
from app.persistence.file_repository import SqliteFileRepository
from app.persistence.sqlite import SqliteConnectionProvider

from .conftest import USER_PASSWORD, auth_header, sign_in

FULL_DOC = "\n".join(f"{field_id}: evidence for {field_id}" for field_id in TRACE_FIELD_IDS)


def _actor(account: UserAccount) -> IdentityContext:
    return IdentityContext(
        user_id=account.id,
        email=account.email,
        display_name=account.display_name,
        role=account.role,
    )


def _service(settings: Settings, audit: SqliteAuditRecorder):
    return dependencies.build_file_lifecycle_service(settings, audit=audit)


def test_intake_reaches_ready_with_coverage_storage_and_vector_refs(
    settings: Settings, audit: SqliteAuditRecorder, user_account: UserAccount
) -> None:
    service = _service(settings, audit)
    outcome = service.intake(
        _actor(user_account),
        file_name="ISS-20260701-004.md",
        content_type="text/markdown",
        payload=FULL_DOC.encode("utf-8"),
        document_type=DocumentType.ISSUE,
    )

    assert outcome.succeeded
    assert outcome.value is not None
    stored = outcome.value.file
    assert stored.lifecycle is FileLifecycle.READY
    assert stored.coverage.parsed_count == 15
    assert stored.document_type is DocumentType.ISSUE
    chunks = outcome.value.chunks
    assert chunks
    assert all(chunk.source_file == "ISS-20260701-004.md" for chunk in chunks)
    assert all(chunk.vector_id for chunk in chunks)

    storage = LocalFileStorageAdapter(settings)
    assert storage.exists(stored.storage_key)
    assert storage.read(stored.storage_key).decode("utf-8") == FULL_DOC

    records = SqliteFileRepository(SqliteConnectionProvider(settings))
    persisted = records.chunks_for(stored.id)
    assert len(persisted) == len(chunks)

    index = ChromaVectorIndexAdapter(settings)
    assert EVIDENCE_COLLECTION in index.collection_names()


def test_image_only_pdf_is_rejected(
    settings: Settings, audit: SqliteAuditRecorder, user_account: UserAccount
) -> None:
    service = _service(settings, audit)
    outcome = service.intake(
        _actor(user_account),
        file_name="scan.pdf",
        content_type="application/pdf",
        payload=b"%PDF-1.4\n1 0 obj\n<<>>\nendobj\n%%EOF",
        document_type=DocumentType.OTHER,
    )
    assert not outcome.succeeded
    assert outcome.details["file"] == "image_only"


def test_docx_text_is_parsed_through_the_adapter() -> None:
    document = (
        b'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        b'<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        b"<w:body><w:p><w:r><w:t>problem_description: cluster failover</w:t></w:r></w:p>"
        b"</w:body></w:document>"
    )
    buffer = BytesIO()
    with ZipFile(buffer, "w", ZIP_DEFLATED) as archive:
        archive.writestr("word/document.xml", document)
    text = parse_document(file_name="note.docx", payload=buffer.getvalue())
    assert "cluster failover" in text


def test_deleted_file_is_recoverable_then_purged_from_storage_and_index(
    settings: Settings, audit: SqliteAuditRecorder, user_account: UserAccount
) -> None:
    service = _service(settings, audit)
    actor = _actor(user_account)
    created = service.intake(
        actor,
        file_name="keep.md",
        content_type="text/markdown",
        payload=FULL_DOC.encode("utf-8"),
        document_type=DocumentType.LOG,
    )
    assert created.value is not None
    file_id = created.value.file.id
    storage_key = created.value.file.storage_key

    deleted = service.soft_delete(actor, file_id)
    assert deleted.value is not None
    assert deleted.value.file.lifecycle is FileLifecycle.DELETED

    day_29 = datetime.now(tz=UTC) + timedelta(days=29)
    recovered = service.recover(actor, file_id, now=day_29)
    assert recovered.succeeded
    assert recovered.value is not None
    assert recovered.value.file.lifecycle is FileLifecycle.READY

    service.soft_delete(actor, file_id)
    day_91 = datetime.now(tz=UTC) + timedelta(days=91)
    too_late = service.recover(actor, file_id, now=day_91)
    assert not too_late.succeeded

    purged = service.purge_expired(now=day_91)
    assert file_id in purged
    storage = LocalFileStorageAdapter(settings)
    assert not storage.exists(storage_key)
    assert SqliteFileRepository(SqliteConnectionProvider(settings)).get(file_id) is None

    types = {event.event_type for event in audit.recent()}
    assert AuditEventType.FILE_DELETED in types
    assert AuditEventType.FILE_RECOVERED in types
    assert AuditEventType.FILE_PURGED in types


def test_user_cannot_read_another_users_file(
    settings: Settings,
    audit: SqliteAuditRecorder,
    user_account: UserAccount,
    admin_account: UserAccount,
) -> None:
    service = _service(settings, audit)
    created = service.intake(
        _actor(admin_account),
        file_name="secret.md",
        content_type="text/markdown",
        payload=b"problem_description: hidden",
        document_type=DocumentType.TICKET,
    )
    assert created.value is not None
    denied = service.get_file(_actor(user_account), created.value.file.id)
    assert not denied.succeeded
    listing = service.list_files(_actor(user_account))
    assert listing.total == 0


def test_files_api_upload_list_detail_and_delete(
    client: TestClient, user_account: UserAccount
) -> None:
    del user_account
    token = sign_in(client, "viewer.lee@example.com", USER_PASSWORD)
    headers = auth_header(token)

    refused = client.post(
        "/api/files",
        headers=headers,
        files={"file": ("notes.md", BytesIO(FULL_DOC.encode()), "text/markdown")},
    )
    assert refused.status_code == 422

    uploaded = client.post(
        "/api/files",
        headers=headers,
        data={"document_type": "issue"},
        files={"file": ("ISS-20260701-004.md", BytesIO(FULL_DOC.encode()), "text/markdown")},
    )
    assert uploaded.status_code == 200, uploaded.text
    body = uploaded.json()
    assert body["lifecycle"] == "ready"
    assert body["parsed_count"] == 15
    assert body["field_total"] == 15
    assert len(body["coverage"]) == 15
    assert all(row["covered"] for row in body["coverage"])
    assert body["chunks"]
    assert body["chunks"][0]["source_file"] == "ISS-20260701-004.md"

    listing = client.get("/api/files", headers=headers)
    assert listing.status_code == 200
    assert listing.json()["total"] == 1
    file_id = listing.json()["items"][0]["id"]

    detail = client.get(f"/api/files/{file_id}", headers=headers)
    assert detail.status_code == 200
    assert detail.json()["document_type"] == "issue"

    deleted = client.post(f"/api/files/{file_id}/delete", headers=headers)
    assert deleted.status_code == 200
    assert deleted.json()["lifecycle"] == "deleted"

    empty = client.get("/api/files", headers=headers)
    assert empty.json()["total"] == 0
    recoverable = client.get("/api/files?status=deleted", headers=headers)
    assert recoverable.json()["total"] == 1
