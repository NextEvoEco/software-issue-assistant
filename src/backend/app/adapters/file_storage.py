"""Local file storage adapter."""

from __future__ import annotations

from pathlib import Path, PurePosixPath

from app.core.config import Settings
from app.domain.health import ComponentHealth, HealthState

COMPONENT_NAME = "file_storage"


class LocalFileStorageAdapter:
    """Stores file content on the local filesystem under the configured data directory."""

    def __init__(self, settings: Settings) -> None:
        self._root = settings.file_storage_path

    @property
    def root(self) -> Path:
        return self._root

    def _resolve(self, key: str) -> Path:
        # Keys are storage-relative identifiers, never caller-supplied absolute paths.
        relative = PurePosixPath(key)
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError(f"invalid storage key: {key!r}")
        return self._root.joinpath(*relative.parts)

    def write(self, key: str, content: bytes) -> str:
        target = self._resolve(key)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
        return key

    def read(self, key: str) -> bytes:
        return self._resolve(key).read_bytes()

    def exists(self, key: str) -> bool:
        return self._resolve(key).is_file()

    def delete(self, key: str) -> None:
        self._resolve(key).unlink(missing_ok=True)

    def check_health(self) -> ComponentHealth:
        try:
            self._root.mkdir(parents=True, exist_ok=True)
        except OSError as error:
            return ComponentHealth(COMPONENT_NAME, HealthState.UNAVAILABLE, str(error))
        return ComponentHealth(COMPONENT_NAME, HealthState.READY, str(self._root))
