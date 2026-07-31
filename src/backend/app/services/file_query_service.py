"""Query services for file list and segments."""

from __future__ import annotations

from datetime import datetime

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.file_enums import FileType
from app.repositories import FileListFilters, FileRepository, SegmentRepository


class FileQueryService:
    def __init__(self, session: AsyncSession) -> None:
        self._files = FileRepository(session)
        self._segments = SegmentRepository(session)

    async def list_files(
        self,
        owner_id: str,
        *,
        page: int,
        limit: int,
        search: str | None,
        file_type: str | None,
        document_type: str | None,
        start_date: datetime | None,
        end_date: datetime | None,
    ) -> dict[str, object]:
        if page < 1:
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="page must be >= 1")
        if limit < 1 or limit > 100:
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="limit must be between 1 and 100")
        if start_date and end_date and start_date > end_date:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="startDate must be before endDate",
            )

        parsed_type = None
        if file_type:
            try:
                parsed_type = FileType(file_type.upper())
            except ValueError as exc:
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                    detail="Invalid fileType",
                ) from exc

        rows, total = await self._files.list_files(
            owner_id,
            page=page,
            limit=limit,
            filters=FileListFilters(
                search=search,
                file_type=parsed_type,
                document_type=document_type,
                start_date=start_date,
                end_date=end_date,
            ),
        )
        return {
            "files": [self._serialize_file(row) for row in rows],
            "total": total,
            "page": page,
            "limit": limit,
        }

    async def list_segments(self, file_id: str, owner_id: str) -> dict[str, object]:
        record = await self._files.get_by_id(file_id, owner_id)
        if record is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="File not found")

        segments = await self._segments.list_by_file_id(file_id, owner_id)
        return {
            "segments": [
                {
                    "id": segment.id,
                    "fileId": segment.file_id,
                    "content": segment.content,
                    "fieldType": segment.field_type,
                    "location": {
                        "page": segment.page,
                        "line": segment.line,
                    },
                    "uploadedAt": record.uploaded_at.isoformat(),
                }
                for segment in segments
            ]
        }

    def _serialize_file(self, record) -> dict[str, object]:
        return {
            "id": record.id,
            "name": record.name,
            "mime": record.mime,
            "size": record.size,
            "uploadedAt": record.uploaded_at.isoformat(),
            "type": record.file_type,
            "documentType": record.document_type,
            "stage": record.stage,
            "parsedFields": self._files.parsed_fields_list(record),
        }
