from __future__ import annotations

from fastapi import APIRouter, Header
from pydantic import BaseModel

from app.core.errors import AppError
from app.core.responses import success_response
from auth.authz.router import _session_user
from auth.service import AuthenticationService
from files.models import DocumentType
from files.service import FileUploadService, UnsupportedFileError, WorkflowBlockedError


class UploadPayload(BaseModel):
    filename: str
    size_bytes: int
    document_type: DocumentType


def create_files_router(auth_service: AuthenticationService, file_service: FileUploadService) -> APIRouter:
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

    return router
