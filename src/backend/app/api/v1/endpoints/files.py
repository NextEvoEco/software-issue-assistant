"""File upload and management endpoints."""

from __future__ import annotations

from datetime import datetime
from typing import Annotated, Optional

from fastapi import APIRouter, Depends, File, HTTPException, Query, UploadFile, status
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies import CurrentUser
from app.db.session import get_db
from app.repositories import FileRepository
from app.schemas.files import UploadItemResponse, UploadResponse
from app.services.file_query_service import FileQueryService
from app.services.file_status_stream import stream_file_status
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


@router.get("")
async def list_files(
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    search: Optional[str] = None,
    fileType: Optional[str] = None,
    documentType: Optional[str] = None,
    startDate: Optional[datetime] = None,
    endDate: Optional[datetime] = None,
) -> dict[str, object]:
    service = FileQueryService(db)
    return await service.list_files(
        current_user.id,
        page=page,
        limit=limit,
        search=search,
        file_type=fileType,
        document_type=documentType,
        start_date=startDate,
        end_date=endDate,
    )


@router.get("/{file_id}/status")
async def file_status_stream(
    file_id: str,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
) -> StreamingResponse:
    record = await FileRepository(db).get_by_id(file_id, current_user.id)
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="File not found")

    return StreamingResponse(
        stream_file_status(file_id, current_user.id),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
        },
    )


@router.get("/{file_id}/segments")
async def list_file_segments(
    file_id: str,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
) -> dict[str, object]:
    service = FileQueryService(db)
    return await service.list_segments(file_id, current_user.id)
