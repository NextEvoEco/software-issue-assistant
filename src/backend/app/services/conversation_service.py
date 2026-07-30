"""Orchestrate clarification → retrieval → grounded answer for one request."""

from __future__ import annotations

import asyncio
import json
import logging
from collections.abc import AsyncIterator

from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.conversation import (
    ConversationRequest,
    StreamEvent,
    StreamEventType,
)
from app.services.evidence_retrieval import EvidenceRetrievalService
from app.services.problem_determination import evaluate_conversation_turn
from app.services.trace_answer_assembler import TraceAnswerAssembler

logger = logging.getLogger(__name__)


class ConversationService:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session
        self._retrieval = EvidenceRetrievalService(session)
        self._assembler = TraceAnswerAssembler()

    async def respond(self, *, owner_id: str, request: ConversationRequest):
        determination, clarifying = evaluate_conversation_turn(request)
        if clarifying is not None:
            return clarifying

        retrieval = await self._retrieval.retrieve(
            owner_id=owner_id,
            determination=determination,
        )
        return self._assembler.assemble(retrieval)

    async def stream(
        self,
        *,
        owner_id: str,
        request: ConversationRequest,
        cancel_event: asyncio.Event | None = None,
    ) -> AsyncIterator[str]:
        cancel_event = cancel_event or asyncio.Event()

        def _cancelled() -> bool:
            return cancel_event.is_set()

        yield _sse(
            StreamEvent(event=StreamEventType.STATUS, message="determining_problem")
        )
        if _cancelled():
            yield _sse(StreamEvent(event=StreamEventType.CANCELLED, message="cancelled"))
            return

        determination, clarifying = evaluate_conversation_turn(request)
        if clarifying is not None:
            yield _sse(StreamEvent(event=StreamEventType.RESULT, result=clarifying))
            yield _sse(StreamEvent(event=StreamEventType.DONE))
            return

        if _cancelled():
            yield _sse(StreamEvent(event=StreamEventType.CANCELLED, message="cancelled"))
            return

        yield _sse(StreamEvent(event=StreamEventType.STATUS, message="retrieving_evidence"))
        try:
            retrieval = await self._retrieval.retrieve(
                owner_id=owner_id,
                determination=determination,
            )
        except Exception:  # noqa: BLE001
            logger.exception("conversation_retrieval_failed owner=%s", owner_id)
            yield _sse(
                StreamEvent(
                    event=StreamEventType.ERROR,
                    message="Unable to retrieve evidence for this query.",
                )
            )
            return

        if _cancelled():
            yield _sse(StreamEvent(event=StreamEventType.CANCELLED, message="cancelled"))
            return

        yield _sse(StreamEvent(event=StreamEventType.STATUS, message="assembling_answer"))
        result = self._assembler.assemble(retrieval)
        yield _sse(StreamEvent(event=StreamEventType.RESULT, result=result))
        yield _sse(StreamEvent(event=StreamEventType.DONE))


def _sse(event: StreamEvent) -> str:
    payload = event.model_dump(mode="json")
    return f"data: {json.dumps(payload)}\n\n"
