from __future__ import annotations

from fastapi import APIRouter, Header
from pydantic import BaseModel

from app.core.errors import AppError
from app.core.responses import success_response
from auth.authz.router import _session_user
from auth.service import AuthenticationService
from files.management import FileManagementService, FileNotFoundError
from files.models import DocumentType
from files.pipeline import ProcessingService, UnsupportedContentError
from files.service import FileUploadService, UnsupportedFileError, WorkflowBlockedError


class UploadPayload(BaseModel):
    filename: str
    size_bytes: int
    document_type: DocumentType


class ProcessPayload(BaseModel):
    content: str


def create_files_router(
    auth_service: AuthenticationService,
    file_service: FileUploadService,
    processing_service: ProcessingService | None = None,
    management_service: FileManagementService | None = None,
) -> APIRouter:
    router = APIRouter(prefix="/api/files", tags=["files"])

    @router.post("/upload")
    async def upload(payload: UploadPayload, authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        try:
            item = file_service.register_upload(
                requester,
                filename=payload.filename,
                size_bytes=payload.size_bytes,
                document_type=payload.document_type.value,
            )
        except WorkflowBlockedError as exc:
            raise AppError(
                "llm_unconfigured_blocked",
                "Upload is blocked because there is no valid LLM configuration.",
                details={"reasons": exc.reasons, "contact_admin": "Contact an administrator."},
            ) from exc
        except UnsupportedFileError as exc:
            raise AppError("unsupported_file", str(exc)) from exc
        return success_response({"item": item.__dict__})

    @router.get("/queue")
    async def queue(authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        return success_response({"items": [item.__dict__ for item in file_service.list_queue(requester)]})

    @router.post("/queue/{item_id}/cancel")
    async def cancel(item_id: str, authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        try:
            item = file_service.cancel(requester, item_id)
        except ValueError as exc:
            raise AppError("validation_failed", str(exc)) from exc
        return success_response({"item": item.__dict__})

    if processing_service is not None:

        @router.post("/{item_id}/process")
        async def process(item_id: str, payload: ProcessPayload, authorization: str = Header(default="")):
            requester = _session_user(auth_service, authorization)
            try:
                coverage = processing_service.process(requester, item_id, payload.content)
            except WorkflowBlockedError as exc:
                raise AppError(
                    "llm_unconfigured_blocked",
                    "Processing is blocked because there is no valid LLM configuration.",
                    details={"reasons": exc.reasons},
                ) from exc
            except UnsupportedContentError as exc:
                raise AppError("unsupported_file", str(exc)) from exc
            except ValueError as exc:
                raise AppError("validation_failed", str(exc)) from exc
            return success_response(
                {"total": coverage.total, "covered": coverage.covered, "categories": coverage.categories}
            )

        @router.get("/{item_id}/coverage")
        async def coverage(item_id: str, authorization: str = Header(default="")):
            _session_user(auth_service, authorization)
            result = processing_service.coverage_for(item_id)
            return success_response(
                {"total": result.total, "covered": result.covered, "categories": result.categories}
            )

    if management_service is not None:

        @router.get("/list")
        async def list_files(
            status: str | None = None,
            document_type: str | None = None,
            min_fields: int | None = None,
            authorization: str = Header(default=""),
        ):
            requester = _session_user(auth_service, authorization)
            files = management_service.list_files(
                requester, status=status, document_type=document_type, min_fields=min_fields
            )
            return success_response({"files": [item.__dict__ for item in files]})

        @router.get("/{item_id}/detail")
        async def detail(item_id: str, authorization: str = Header(default="")):
            requester = _session_user(auth_service, authorization)
            try:
                return success_response(management_service.file_detail(requester, item_id))
            except FileNotFoundError as exc:
                raise AppError("validation_failed", str(exc)) from exc

        @router.post("/{item_id}/delete")
        async def delete(item_id: str, authorization: str = Header(default="")):
            requester = _session_user(auth_service, authorization)
            try:
                return success_response(management_service.soft_delete(requester, item_id))
            except FileNotFoundError as exc:
                raise AppError("validation_failed", str(exc)) from exc

        @router.post("/{item_id}/recover")
        async def recover(item_id: str, authorization: str = Header(default="")):
            requester = _session_user(auth_service, authorization)
            try:
                return success_response(management_service.recover(requester, item_id))
            except FileNotFoundError as exc:
                raise AppError("validation_failed", str(exc)) from exc

    return router
