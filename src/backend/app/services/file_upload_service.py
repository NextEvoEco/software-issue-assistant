"""Upload orchestration for file API."""

from __future__ import annotations

from datetime import datetime, timezone

from fastapi import HTTPException, UploadFile, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User
from app.repositories import FileRepository
from app.services.file_job_service import enqueue_file_processing
from app.services.file_storage import FileStorageService
from app.services.file_validation import validate_batch


class FileUploadService:
    def __init__(
        self,
        session: AsyncSession,
        storage: FileStorageService | None = None,
    ) -> None:
        self._session = session
        self._files = FileRepository(session)
        self._storage = storage or FileStorageService()

    async def upload_files(
        self,
        *,
        owner: User,
        uploads: list[UploadFile],
    ) -> list[dict[str, object]]:
        raw_items: list[tuple[str, bytes, str | None]] = []
        for upload in uploads:
            content = await upload.read()
            raw_items.append((upload.filename or "upload", content, upload.content_type))

        validated, errors = validate_batch(raw_items)
        if errors:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "message": "Upload validation failed",
                    "errors": [{"filename": err.filename, "message": err.message} for err in errors],
                },
            )

        results: list[dict[str, object]] = []
        for item in validated:
            record = await self._files.create(
                owner_id=owner.id,
                name=item.filename,
                mime=item.mime,
                size=len(item.content),
                file_type=item.file_type,
                storage_path="pending",
                uploaded_at=datetime.now(timezone.utc),
            )
            storage_path = await self._storage.save(
                owner_id=owner.id,
                file_id=record.id,
                file_type=item.file_type,
                content=item.content,
            )
            record.storage_path = storage_path
            record.upload_progress = 100
            await self._session.flush()

            enqueue_file_processing(record.id, owner.id)
            results.append(
                {
                    "id": record.id,
                    "name": record.name,
                    "size": record.size,
                    "uploadedAt": record.uploaded_at.isoformat(),
                }
            )

        await self._session.commit()
        return results
