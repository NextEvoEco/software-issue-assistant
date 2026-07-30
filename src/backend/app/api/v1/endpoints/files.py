"""File upload and management endpoints."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, File, UploadFile
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies import CurrentUser
from app.db.session import get_db
from app.schemas.files import UploadItemResponse, UploadResponse
from app.services.file_upload_service import FileUploadService

router = APIRouter(prefix="/files", tags=["files"])


@router.post("", response_model=UploadResponse, status_code=201)
async def upload_files(
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
    files: Annotated[list[UploadFile], File(...)],
) -> UploadResponse:
    service = FileUploadService(db)
    uploads = await service.upload_files(owner=current_user, uploads=files)
    return UploadResponse(
        uploads=[UploadItemResponse.model_validate(item) for item in uploads],
    )
