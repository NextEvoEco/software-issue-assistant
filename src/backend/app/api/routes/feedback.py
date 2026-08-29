"""Feedback, Chat History, and New Issue routes (`FR-FEEDBACK-001`–`008`)."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from app.api.dependencies import get_feedback_enrichment_service
from app.api.errors import error_response
from app.api.security import current_identity
from app.domain.feedback import (
    QUICK_TAGS,
    ChatHistorySummary,
    FeedbackRecord,
    IssueHistorySummary,
    NewIssueRecord,
)
from app.domain.identity import IdentityContext
from app.services.feedback import FeedbackEnrichmentService

router = APIRouter(prefix="/feedback", tags=["feedback"])

Identity = Annotated[IdentityContext, Depends(current_identity)]
Feedbacks = Annotated[FeedbackEnrichmentService, Depends(get_feedback_enrichment_service)]


class FeedbackBody(BaseModel):
    stars: float
    tags: list[str] = Field(default_factory=list)
    comment: str | None = None
    query: str
    answer_summary: str
    field_ids: list[str] = Field(default_factory=list)


class IssueBody(BaseModel):
    query: str
    answer_summary: str = ""
    linked_evidence: str = ""
    fields: dict[str, str | None] = Field(default_factory=dict)


def _feedback_json(record: FeedbackRecord) -> dict[str, object]:
    payload: dict[str, object] = {
        "id": record.id,
        "created_at": record.created_at.isoformat(),
        "actor_id": record.actor_id,
        "actor_email": record.actor_email,
        "actor_name": record.actor_name,
        "stars": record.stars,
        "rating_10": record.rating_10,
        "tags": list(record.tags),
        "comment": record.comment,
        "query": record.query,
        "answer_summary": record.answer_summary,
        "self_eval_status": record.self_eval_status.value,
        "self_eval_error": record.self_eval_error,
        "evaluation": record.evaluation.scores() if record.evaluation else None,
    }
    return payload


def _issue_json(record: NewIssueRecord) -> dict[str, object]:
    return {
        "id": record.id,
        "created_at": record.created_at.isoformat(),
        "actor_id": record.actor_id,
        "actor_email": record.actor_email,
        "actor_name": record.actor_name,
        "query": record.query,
        "answer_summary": record.answer_summary,
        "linked_evidence": record.linked_evidence,
        "fields": [
            {
                "field_id": item.field_id,
                "category": item.category.value,
                "value": item.value,
                "covered": bool(item.value),
            }
            for item in record.fields
        ],
        "status": record.status.value,
        "file_id": record.file_id,
        "document_type": record.document_type,
        "covered_count": record.covered_count,
        "title": record.title,
    }


def _chat_json(summary: ChatHistorySummary) -> dict[str, object]:
    return {
        "average_rating": summary.average_rating,
        "rated_count": summary.rated_count,
        "low_score_count": summary.low_score_count,
        "new_issues_created": summary.new_issues_created,
        "dimension_averages": summary.dimension_averages,
        "tag_counts": summary.tag_counts,
        "weekly_trend": [{"day": day, "average": average} for day, average in summary.weekly_trend],
        "items": [_feedback_json(item) for item in summary.items],
        "quick_tags": list(QUICK_TAGS),
    }


def _history_json(summary: IssueHistorySummary) -> dict[str, object]:
    return {
        "created_by_me": summary.created_by_me,
        "team_count": summary.team_count,
        "open_count": summary.open_count,
        "fields_captured": summary.fields_captured,
        "items": [_issue_json(item) for item in summary.items],
    }


@router.post("")
def submit_feedback(body: FeedbackBody, identity: Identity, service: Feedbacks) -> JSONResponse:
    outcome = service.submit_feedback(
        identity,
        stars=body.stars,
        tags=tuple(body.tags),
        comment=body.comment,
        query=body.query,
        answer_summary=body.answer_summary,
        field_ids=tuple(body.field_ids),
    )
    if not outcome.succeeded or outcome.value is None:
        return error_response(outcome)
    return JSONResponse(_feedback_json(outcome.value))


@router.get("/analytics")
def chat_history(identity: Identity, service: Feedbacks) -> JSONResponse:
    del identity
    return JSONResponse(_chat_json(service.chat_history()))


@router.post("/issues")
def create_issue(body: IssueBody, identity: Identity, service: Feedbacks) -> JSONResponse:
    outcome = service.create_issue(
        identity,
        query=body.query,
        answer_summary=body.answer_summary,
        linked_evidence=body.linked_evidence,
        fields=body.fields,
    )
    if not outcome.succeeded or outcome.value is None:
        return error_response(outcome)
    return JSONResponse(_issue_json(outcome.value))


@router.get("/issues")
def list_issues(
    identity: Identity,
    service: Feedbacks,
    q: str | None = None,
    creator: str | None = None,
    status: str | None = None,
    min_fields: int | None = Query(default=None),
    max_fields: int | None = Query(default=None),
) -> JSONResponse:
    return JSONResponse(
        _history_json(
            service.issue_history(
                identity,
                q=q,
                creator=creator,
                status=status,
                min_fields=min_fields,
                max_fields=max_fields,
            )
        )
    )
