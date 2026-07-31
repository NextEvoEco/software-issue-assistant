"""Answer feedback ORM model."""

from __future__ import annotations

from typing import Optional
from uuid import uuid4

from sqlalchemy import ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base, TimestampMixin
from app.models.feedback_enums import AssessmentStatus


class AnswerFeedback(Base, TimestampMixin):
    __tablename__ = "answer_feedback"
    __table_args__ = (
        UniqueConstraint("owner_id", "answer_id", name="uq_answer_feedback_owner_answer"),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    owner_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    answer_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("conversation_answers.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    rating: Mapped[int] = mapped_column(Integer, nullable=False)
    tags_json: Mapped[str] = mapped_column(Text, nullable=False, default="[]")
    comment: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    assessment_status: Mapped[str] = mapped_column(
        String(16),
        nullable=False,
        default=AssessmentStatus.PENDING.value,
        index=True,
    )
    idempotency_key: Mapped[Optional[str]] = mapped_column(String(64), nullable=True, unique=True)
