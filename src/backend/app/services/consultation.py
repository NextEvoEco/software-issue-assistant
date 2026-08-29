"""Stateless Problem Trace consultation (`SDS-CMP-007`, `FR-SEARCH-*`)."""

from __future__ import annotations

from app.adapters.contracts import AiProvider, VectorIndex
from app.domain.consultation import (
    AnswerState,
    ConversationMessage,
    ScoredChunk,
    TraceAnswer,
    assemble_answer,
    default_clarification,
    looks_incomplete,
    token_similarity,
)
from app.domain.identity import IdentityContext
from app.domain.results import Outcome, OutcomeStatus
from app.persistence.file_repository import SqliteFileRepository


class ConsultationService:
    def __init__(
        self, *, vectors: VectorIndex, ai: AiProvider, files: SqliteFileRepository
    ) -> None:
        self._vectors = vectors
        self._ai = ai
        self._files = files

    def consult(
        self,
        actor: IdentityContext,
        *,
        messages: tuple[ConversationMessage, ...],
        skip_clarification: bool = False,
    ) -> Outcome[TraceAnswer]:
        del actor
        question = _latest_user_question(messages)
        if not question:
            return Outcome.failure(
                OutcomeStatus.VALIDATION_FAILURE,
                "Enter a support question to search.",
            )
        history = tuple(item.content for item in messages if item.role == "user")
        if not skip_clarification:
            suggestion = self._ai.suggest_clarification(question, history)
            if suggestion is None and looks_incomplete(question):
                suggestion = default_clarification()
            if suggestion is not None:
                return Outcome.success(
                    TraceAnswer(
                        state=AnswerState.CLARIFYING,
                        fields=assemble_answer(question, ()).fields,
                        confidence=0,
                        avg_similarity=0.0,
                        summary=suggestion.prompt,
                        chunks=(),
                        clarification=suggestion,
                    )
                )
        scored = self._retrieve(question)
        return Outcome.success(assemble_answer(question, scored))

    def _retrieve(self, question: str) -> tuple[ScoredChunk, ...]:
        scored = self._vectors.query(question, limit=8)
        if scored:
            return scored
        ranked = [
            ScoredChunk(chunk=chunk, similarity=token_similarity(question, chunk.text))
            for chunk in self._files.all_chunks()
        ]
        ranked = [item for item in ranked if item.similarity > 0]
        ranked.sort(key=lambda item: item.similarity, reverse=True)
        return tuple(ranked[:8])


def _latest_user_question(messages: tuple[ConversationMessage, ...]) -> str:
    for item in reversed(messages):
        if item.role == "user" and item.content.strip():
            return item.content.strip()
    return ""
