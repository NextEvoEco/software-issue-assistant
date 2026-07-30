"""Software Issue segment ORM model."""

from __future__ import annotations

from typing import Optional
from uuid import uuid4

from sqlalchemy import ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


class SoftwareIssueSegment(Base, TimestampMixin):
    __tablename__ = "software_issue_segments"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    file_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("uploaded_files.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    owner_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    content: Mapped[str] = mapped_column(Text, nullable=False)
    field_type: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    page: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    line: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    processing_generation: Mapped[int] = mapped_column(Integer, nullable=False, default=1)

    file: Mapped["UploadedFile"] = relationship(
        "UploadedFile",
        back_populates="segments",
    )
