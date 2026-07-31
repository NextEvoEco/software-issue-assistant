"""Persisted grounded answer snapshot for feedback and issue creation."""

from __future__ import annotations

from typing import Optional
from uuid import uuid4

from sqlalchemy import Boolean, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base, TimestampMixin


class ConversationAnswer(Base, TimestampMixin):
    """Owner-scoped snapshot of a supported Trace answer.

    Chat itself remains request-stateless for history; this table only stores
    answers that may later receive feedback or become structured issues.
    """

    __tablename__ = "conversation_answers"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    owner_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    conversation_id: Mapped[Optional[str]] = mapped_column(String(64), nullable=True, index=True)
    query: Mapped[str] = mapped_column(Text, nullable=False)
    response_json: Mapped[str] = mapped_column(Text, nullable=False)
    response_type: Mapped[str] = mapped_column(String(64), nullable=False, default="Software Issue Assistant")
    low_confidence: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
