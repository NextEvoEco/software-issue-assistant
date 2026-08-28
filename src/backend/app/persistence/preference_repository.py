"""Current-user preference rows. Display name stays on ``user_accounts``."""

from __future__ import annotations

from app.domain.settings import AppearanceTheme, InterfaceLocale, StoredPreferences
from app.persistence.schema import ensure_schema
from app.persistence.sqlite import SqliteConnectionProvider


class SqlitePreferenceRepository:
    def __init__(self, connections: SqliteConnectionProvider) -> None:
        self._connections = connections

    def initialize(self) -> None:
        with self._connections.session() as connection:
            ensure_schema(connection)

    def get(self, user_id: str) -> StoredPreferences:
        with self._connections.session() as connection:
            row = connection.execute(
                """
                SELECT locale, theme, avatar_key, avatar_content_type
                  FROM user_preferences
                 WHERE user_id = ?
                """,
                (user_id,),
            ).fetchone()
        if row is None:
            return StoredPreferences()
        return StoredPreferences(
            locale=InterfaceLocale(row["locale"]),
            theme=AppearanceTheme(row["theme"]),
            avatar_key=row["avatar_key"],
            avatar_content_type=row["avatar_content_type"],
        )

    def save(self, user_id: str, preferences: StoredPreferences) -> None:
        with self._connections.session() as connection:
            connection.execute(
                """
                INSERT INTO user_preferences (
                    user_id, locale, theme, avatar_key, avatar_content_type
                ) VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(user_id) DO UPDATE SET
                    locale = excluded.locale,
                    theme = excluded.theme,
                    avatar_key = excluded.avatar_key,
                    avatar_content_type = excluded.avatar_content_type
                """,
                (
                    user_id,
                    preferences.locale.value,
                    preferences.theme.value,
                    preferences.avatar_key,
                    preferences.avatar_content_type,
                ),
            )
