"""Persist uploaded file bytes to local storage."""

from __future__ import annotations

import os
from pathlib import Path
from uuid import uuid4

import aiofiles

from app.core.config import get_settings
from app.models.file_enums import FileType
from app.services.file_validation import extension_for_type


class FileStorageService:
    def __init__(self, base_dir: str | None = None) -> None:
        settings = get_settings()
        self._base_dir = Path(base_dir or settings.upload_dir)

    async def save(self, *, owner_id: str, file_id: str, file_type: FileType, content: bytes) -> str:
        owner_dir = self._base_dir / owner_id
        owner_dir.mkdir(parents=True, exist_ok=True)
        suffix = extension_for_type(file_type) or ".bin"
        path = owner_dir / f"{file_id}{suffix}"
        async with aiofiles.open(path, "wb") as handle:
            await handle.write(content)
        return os.fspath(path)
