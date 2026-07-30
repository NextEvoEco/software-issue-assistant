"""Structured issue schemas."""

from __future__ import annotations

from typing import Any, Optional

from pydantic import BaseModel, Field


class IssueCreateRequest(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    type: str
    severity: str
    status: str = "open"
    fields: dict[str, str] = Field(default_factory=dict)
    idempotencyKey: Optional[str] = None


class IssuePreviewResponse(BaseModel):
    answerId: str
    title: str
    type: str
    severity: str
    status: str
    source: dict[str, Any]
    fields: dict[str, str]
    evidence: list[dict[str, Any]]
    query: str
    answerSnapshot: dict[str, Any]
