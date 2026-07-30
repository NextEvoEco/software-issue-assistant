"""Uploaded file ORM model."""

from __future__ import annotations

from datetime import datetime
from typing import Optional
from uuid import uuid4

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin, utcnow
from app.models.file_enums import FileStage, FileType


class UploadedFile(Base, TimestampMixin):
    __tablename__ = "uploaded_files"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    owner_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    name: Mapped[str] = mapped_column(String(500), nullable=False)
    mime: Mapped[str] = mapped_column(String(255), nullable=False)
    size: Mapped[int] = mapped_column(Integer, nullable=False)
    file_type: Mapped[str] = mapped_column(String(16), nullable=False, index=True)
    document_type: Mapped[Optional[str]] = mapped_column(String(64), nullable=True, index=True)
    stage: Mapped[str] = mapped_column(
        String(16),
        nullable=False,
        default=FileStage.UPLOAD.value,
        index=True,
    )
    upload_progress: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    parsed_fields: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
        doc="JSON array of parsed field names",
    )
    storage_path: Mapped[str] = mapped_column(String(1024), nullable=False)
    error_message: Mapped[Optional[str]] = mapped_column(String(1024), nullable=True)
    processing_generation: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    uploaded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=utcnow,
        index=True,
    )

    segments: Mapped[list["SoftwareIssueSegment"]] = relationship(
        "SoftwareIssueSegment",
        back_populates="file",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    def file_type_enum(self) -> FileType:
        return FileType(self.file_type)

    def stage_enum(self) -> FileStage:
        return FileStage(self.stage)
