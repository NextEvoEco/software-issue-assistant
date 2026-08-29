"""Authenticated file upload, listing, and retention (`FR-FILES-001`–`008`)."""

from __future__ import annotations

from datetime import datetime
from typing import Annotated, Literal

from fastapi import APIRouter, Depends, Form, Query, UploadFile
from fastapi.responses import JSONResponse
from starlette import status as http_status

from app.api.dependencies import get_file_lifecycle_service
from app.api.errors import error_response
from app.api.security import client_ip, current_identity
from app.domain.files import TRACE_FIELDS, DocumentType, EvidenceChunk, StoredFile
from app.domain.identity import IdentityContext
from app.domain.results import Outcome, OutcomeStatus
from app.services.file_lifecycle import FileDetail, FileLifecycleService, FileList

router = APIRouter(prefix="/files", tags=["files"])

Identity = Annotated[IdentityContext, Depends(current_identity)]
Files = Annotated[FileLifecycleService, Depends(get_file_lifecycle_service)]
ClientIp = Annotated[str | None, Depends(client_ip)]

StatusFilter = Literal[
    "pending",
    "uploading",
    "parsing",
    "indexing",
    "ready",
    "error",
    "deleted",
    "not_analyzed",
]


def _iso(value: datetime | None) -> str | None:
    return value.isoformat() if value is not None else None


def _file_json(
    stored: StoredFile, *, chunks: tuple[EvidenceChunk, ...] | None = None
) -> dict[str, object]:
    payload: dict[str, object] = {
        "id": stored.id,
        "file_name": stored.file_name,
        "document_type": stored.document_type.value,
        "content_type": stored.content_type,
        "size_bytes": stored.size_bytes,
        "lifecycle": stored.lifecycle.value,
        "parsed_count": stored.coverage.parsed_count,
        "field_total": len(TRACE_FIELDS),
        "coverage": [
            {"field_id": field_id, "category": category.value, "covered": covered}
            for field_id, category, covered in stored.coverage.as_rows()
        ],
        "chunk_count": stored.chunk_count,
        "error_message": stored.error_message,
        "owner_id": stored.owner_id,
        "owner_email": stored.owner_email,
        "created_at": _iso(stored.created_at),
        "uploaded_at": _iso(stored.uploaded_at),
        "parsed_at": _iso(stored.parsed_at),
        "indexed_at": _iso(stored.indexed_at),
        "deleted_at": _iso(stored.deleted_at),
        "recoverable_until": _iso(stored.recoverable_until()),
        "cancelled": stored.cancelled,
    }
    if chunks is not None:
        payload["chunks"] = [
            {
                "id": chunk.id,
                "fields": list(chunk.fields),
                "text": chunk.text,
                "source_file": chunk.source_file,
                "location": chunk.location,
                "vector_id": chunk.vector_id,
            }
            for chunk in chunks
        ]
    return payload


def _detail_response(outcome: Outcome[FileDetail]) -> JSONResponse:
    if not outcome.succeeded or outcome.value is None:
        response = error_response(outcome)
        if outcome.status is OutcomeStatus.NO_RESULTS:
            response.status_code = http_status.HTTP_404_NOT_FOUND
        return response
    return JSONResponse(_file_json(outcome.value.file, chunks=outcome.value.chunks))


@router.post("")
async def upload_file(
    identity: Identity,
    service: Files,
    file: UploadFile,
    document_type: Annotated[str | None, Form()] = None,
) -> JSONResponse:
    payload = await file.read()
    parsed_type: DocumentType | None = None
    if document_type:
        try:
            parsed_type = DocumentType(document_type)
        except ValueError:
            return error_response(
                Outcome.failure(
                    OutcomeStatus.VALIDATION_FAILURE,
                    "Choose a document type before uploading.",
                    {"file": "missing_document_type"},
                )
            )
    return _detail_response(
        service.intake(
            identity,
            file_name=file.filename or "upload",
            content_type=file.content_type,
            payload=payload,
            document_type=parsed_type,
        )
    )


@router.get("")
def list_files(
    identity: Identity,
    service: Files,
    q: str | None = None,
    status: Annotated[StatusFilter | None, Query()] = None,
    document_type: DocumentType | None = None,
    min_coverage: int | None = None,
    max_coverage: int | None = None,
) -> JSONResponse:
    listing: FileList = service.list_files(
        identity,
        q=q,
        status=status,
        document_type=document_type,
        min_coverage=min_coverage,
        max_coverage=max_coverage,
    )
    return JSONResponse(
        {
            "items": [_file_json(item) for item in listing.items],
            "total": listing.total,
        }
    )


@router.get("/{file_id}")
def read_file(file_id: str, identity: Identity, service: Files) -> JSONResponse:
    return _detail_response(service.get_file(identity, file_id))


@router.post("/{file_id}/cancel")
def cancel_file(file_id: str, identity: Identity, service: Files) -> JSONResponse:
    return _detail_response(service.cancel(identity, file_id))


@router.post("/{file_id}/delete")
def delete_file(
    file_id: str, identity: Identity, service: Files, ip_address: ClientIp
) -> JSONResponse:
    return _detail_response(service.soft_delete(identity, file_id, ip_address=ip_address))


@router.post("/{file_id}/recover")
def recover_file(
    file_id: str, identity: Identity, service: Files, ip_address: ClientIp
) -> JSONResponse:
    return _detail_response(service.recover(identity, file_id, ip_address=ip_address))
