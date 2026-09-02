from __future__ import annotations

from fastapi import APIRouter, Header
from pydantic import BaseModel

from app.core.responses import success_response
from auth.authz.router import _session_user
from auth.service import AuthenticationService
from search.answer import AnswerAssemblyService
from search.retrieval import RetrievalService
from search.service import ConsultationService


class ConsultPayload(BaseModel):
    question: str
    conversation_context: str = ""
    clarification_answers: list[str] = []
    skip_clarification: bool = False


class RetrievePayload(BaseModel):
    query: str
    limit: int = 5
    min_similarity: float | None = None


class AnswerPayload(BaseModel):
    query: str
    limit: int = 5


def create_search_router(
    auth_service: AuthenticationService,
    consultation_service: ConsultationService,
    retrieval_service: RetrievalService | None = None,
    answer_service: AnswerAssemblyService | None = None,
) -> APIRouter:
    router = APIRouter(prefix="/api/search", tags=["search"])

    @router.post("/consult")
    async def consult(payload: ConsultPayload, authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        outcome = consultation_service.run_consultation(
            requester,
            question=payload.question,
            conversation_context=payload.conversation_context,
            clarification_answers=payload.clarification_answers,
            skip_clarification=payload.skip_clarification,
        )
        return success_response(outcome.__dict__)

    if retrieval_service is not None:

        @router.post("/retrieve")
        async def retrieve(payload: RetrievePayload, authorization: str = Header(default="")):
            requester = _session_user(auth_service, authorization)
            chunks = retrieval_service.retrieve(
                requester,
                query=payload.query,
                limit=payload.limit,
                min_similarity=payload.min_similarity,
            )
            return success_response({"results": [chunk.__dict__ for chunk in chunks]})

    if retrieval_service is not None and answer_service is not None:

        @router.post("/answer")
        async def answer(payload: AnswerPayload, authorization: str = Header(default="")):
            requester = _session_user(auth_service, authorization)
            chunks = retrieval_service.retrieve(requester, query=payload.query, limit=payload.limit)
            structured = answer_service.assemble(chunks)
            return success_response(
                {
                    "state": structured.state,
                    "confidence": structured.confidence,
                    "confidence_band": structured.confidence_band,
                    "summary": structured.summary,
                    "categories": {
                        category: [field.__dict__ for field in fields]
                        for category, fields in structured.categories.items()
                    },
                    "trace": [block.__dict__ for block in structured.trace],
                }
            )

    return router
