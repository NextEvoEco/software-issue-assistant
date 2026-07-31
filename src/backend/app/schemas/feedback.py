"""Feedback schemas."""

from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, Field


class FeedbackSubmitRequest(BaseModel):
    rating: int = Field(ge=1, le=10)
    tags: list[str] = Field(default_factory=list)
    comment: Optional[str] = Field(default=None, max_length=500)
    idempotencyKey: Optional[str] = None
