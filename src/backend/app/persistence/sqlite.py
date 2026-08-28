"""SQLite connection boundary."""

from __future__ import annotations

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

from app.core.config import Settings
from app.domain.health import ComponentHealth, HealthState

COMPONENT_NAME = "structured_storage"


class SqliteConnectionProvider:
    """Hands out short-lived connections to the local SQLite database.

    No table is created here. Each feature task owns its own schema, so T01 must be able
    to open and close a session against an empty database.
    """

    def __init__(self, settings: Settings) -> None:
        self._path = settings.sqlite_path

    @property
    def path(self) -> Path:
        return self._path

    @contextmanager
    def session(self) -> Iterator[sqlite3.Connection]:
        self._path.parent.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(self._path)
        connection.row_factory = sqlite3.Row
        try:
            yield connection
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    def check_health(self) -> ComponentHealth:
        try:
            with self.session() as connection:
                connection.execute("SELECT 1").fetchone()
        except (OSError, sqlite3.Error) as error:
            return ComponentHealth(COMPONENT_NAME, HealthState.UNAVAILABLE, str(error))
        return ComponentHealth(COMPONENT_NAME, HealthState.READY, str(self._path))
