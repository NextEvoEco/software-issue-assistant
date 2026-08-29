"""Stateless Problem Trace search (`FR-SEARCH-001`–`008`)."""

from __future__ import annotations

from typing import Annotated, Literal

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from app.api.dependencies import get_consultation_service
from app.api.errors import error_response
from app.api.security import current_identity
from app.domain.consultation import ConversationMessage, FieldAnswer, TraceAnswer
from app.domain.identity import IdentityContext
from app.services.consultation import ConsultationService

router = APIRouter(prefix="/search", tags=["search"])

Identity = Annotated[IdentityContext, Depends(current_identity)]
Consult = Annotated[ConsultationService, Depends(get_consultation_service)]


class MessageBody(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1)


class SearchBody(BaseModel):
    messages: list[MessageBody] = Field(min_length=1)
    skip_clarification: bool = False


def _field_json(item: FieldAnswer) -> dict[str, object]:
    return {
        "field_id": item.field_id,
        "category": item.category.value,
        "covered": item.covered,
        "value": item.value,
        "source_file": item.source_file,
        "location": item.location,
        "similarity": item.similarity,
    }


def _answer_json(answer: TraceAnswer) -> dict[str, object]:
    payload: dict[str, object] = {
        "state": answer.state.value,
        "summary": answer.summary,
        "confidence": answer.confidence,
        "avg_similarity": answer.avg_similarity,
        "fields": [_field_json(item) for item in answer.fields],
        "chunks": [
            {
                "text": item.chunk.text,
                "source_file": item.chunk.source_file,
                "location": item.chunk.location,
                "fields": list(item.chunk.fields),
                "similarity": item.similarity,
            }
            for item in answer.chunks
        ],
    }
    if answer.clarification is not None:
        payload["clarification"] = {
            "prompt": answer.clarification.prompt,
            "options": list(answer.clarification.options),
        }
    return payload


@router.post("")
def search(body: SearchBody, identity: Identity, service: Consult) -> JSONResponse:
    outcome = service.consult(
        identity,
        messages=tuple(
            ConversationMessage(role=item.role, content=item.content) for item in body.messages
        ),
        skip_clarification=body.skip_clarification,
    )
    if not outcome.succeeded or outcome.value is None:
        return error_response(outcome)
    return JSONResponse(_answer_json(outcome.value))
