"""Pydantic schemas for file APIs."""

from __future__ import annotations

from pydantic import BaseModel, Field


class UploadItemResponse(BaseModel):
    id: str
    name: str
    size: int
    uploadedAt: str = Field(serialization_alias="uploadedAt")

    model_config = {"populate_by_name": True}


class UploadResponse(BaseModel):
    uploads: list[UploadItemResponse]
