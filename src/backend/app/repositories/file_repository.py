"""Owner-scoped persistence for uploaded files."""

from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

from sqlalchemy import Select, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.file_enums import FileStage, FileType
from app.models.uploaded_file import UploadedFile


@dataclass(frozen=True)
class FileListFilters:
    search: Optional[str] = None
    file_type: Optional[FileType] = None
    document_type: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None


class FileRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def create(
        self,
        *,
        owner_id: str,
        name: str,
        mime: str,
        size: int,
        file_type: FileType,
        storage_path: str,
        uploaded_at: Optional[datetime] = None,
    ) -> UploadedFile:
        record = UploadedFile(
            owner_id=owner_id,
            name=name,
            mime=mime,
            size=size,
            file_type=file_type.value,
            storage_path=storage_path,
            stage=FileStage.UPLOAD.value,
            upload_progress=0,
            uploaded_at=uploaded_at,
        )
        self._session.add(record)
        await self._session.flush()
        return record

    async def get_by_id(self, file_id: str, owner_id: str) -> Optional[UploadedFile]:
        stmt = select(UploadedFile).where(
            UploadedFile.id == file_id,
            UploadedFile.owner_id == owner_id,
        )
        result = await self._session.execute(stmt)
        return result.scalar_one_or_none()

    async def list_files(
        self,
        owner_id: str,
        *,
        page: int = 1,
        limit: int = 10,
        filters: Optional[FileListFilters] = None,
    ) -> tuple[list[UploadedFile], int]:
        filters = filters or FileListFilters()
        base = self._owner_query(owner_id, filters)
        total_stmt = select(func.count()).select_from(base.subquery())
        total = int((await self._session.execute(total_stmt)).scalar_one())

        offset = max(page - 1, 0) * limit
        rows_stmt = (
            base.order_by(UploadedFile.uploaded_at.desc())
            .offset(offset)
            .limit(limit)
        )
        rows = (await self._session.execute(rows_stmt)).scalars().all()
        return list(rows), total

    async def update_stage(
        self,
        file_id: str,
        owner_id: str,
        *,
        stage: FileStage,
        upload_progress: Optional[int] = None,
        document_type: Optional[str] = None,
        parsed_fields: Optional[list[str]] = None,
        error_message: Optional[str] = None,
        processing_generation: Optional[int] = None,
    ) -> Optional[UploadedFile]:
        record = await self.get_by_id(file_id, owner_id)
        if record is None:
            return None

        record.stage = stage.value
        if upload_progress is not None:
            record.upload_progress = upload_progress
        if document_type is not None:
            record.document_type = document_type
        if parsed_fields is not None:
            record.parsed_fields = json.dumps(parsed_fields)
        if error_message is not None:
            record.error_message = error_message
        if processing_generation is not None:
            record.processing_generation = processing_generation

        await self._session.flush()
        return record

    def parsed_fields_list(self, record: UploadedFile) -> list[str]:
        if not record.parsed_fields:
            return []
        try:
            data = json.loads(record.parsed_fields)
        except json.JSONDecodeError:
            return []
        if isinstance(data, list):
            return [str(item) for item in data]
        return []

    def _owner_query(self, owner_id: str, filters: FileListFilters) -> Select[tuple[UploadedFile]]:
        stmt: Select[tuple[UploadedFile]] = select(UploadedFile).where(
            UploadedFile.owner_id == owner_id
        )
        if filters.search:
            stmt = stmt.where(UploadedFile.name.ilike(f"%{filters.search}%"))
        if filters.file_type is not None:
            stmt = stmt.where(UploadedFile.file_type == filters.file_type.value)
        if filters.document_type:
            stmt = stmt.where(UploadedFile.document_type == filters.document_type)
        if filters.start_date is not None:
            stmt = stmt.where(UploadedFile.uploaded_at >= filters.start_date)
        if filters.end_date is not None:
            stmt = stmt.where(UploadedFile.uploaded_at <= filters.end_date)
        return stmt
