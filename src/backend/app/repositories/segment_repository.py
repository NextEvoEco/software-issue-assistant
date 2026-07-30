"""Owner-scoped persistence for Software Issue segments."""

from __future__ import annotations

from typing import Optional

from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.software_issue_segment import SoftwareIssueSegment


class SegmentRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def create(
        self,
        *,
        file_id: str,
        owner_id: str,
        content: str,
        field_type: str,
        page: Optional[int] = None,
        line: Optional[int] = None,
        processing_generation: int = 1,
    ) -> SoftwareIssueSegment:
        segment = SoftwareIssueSegment(
            file_id=file_id,
            owner_id=owner_id,
            content=content,
            field_type=field_type,
            page=page,
            line=line,
            processing_generation=processing_generation,
        )
        self._session.add(segment)
        await self._session.flush()
        return segment

    async def list_by_file_id(self, file_id: str, owner_id: str) -> list[SoftwareIssueSegment]:
        stmt = (
            select(SoftwareIssueSegment)
            .where(
                SoftwareIssueSegment.file_id == file_id,
                SoftwareIssueSegment.owner_id == owner_id,
            )
            .order_by(SoftwareIssueSegment.created_at.asc())
        )
        result = await self._session.execute(stmt)
        return list(result.scalars().all())

    async def delete_for_file_generation(
        self,
        file_id: str,
        owner_id: str,
        processing_generation: int,
    ) -> int:
        stmt = (
            delete(SoftwareIssueSegment)
            .where(
                SoftwareIssueSegment.file_id == file_id,
                SoftwareIssueSegment.owner_id == owner_id,
                SoftwareIssueSegment.processing_generation == processing_generation,
            )
            .execution_options(synchronize_session="fetch")
        )
        result = await self._session.execute(stmt)
        return int(result.rowcount or 0)
