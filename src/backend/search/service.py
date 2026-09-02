from __future__ import annotations

from auth.models import AuthenticatedUser
from llm.connection import LLMConnectionService
from search.models import ConsultationOutcome, ConsultationStatus

CLARIFICATION_QUESTIONS = [
    "What environment and version does the problem occur in?",
    "What symptoms or error messages have you observed?",
]


class ConsultationService:
    """Problem input + clarification orchestration (t15).

    Stateless: the backend never persists conversation transcripts. Retrieval (t16) and answer
    assembly (t17) are downstream; this service decides clarification vs. readiness and honors the
    centralized LLM blocking determination (t10).
    """

    def __init__(self, connection_service: LLMConnectionService | None = None) -> None:
        self.connection_service = connection_service

    def run_consultation(
        self,
        requester: AuthenticatedUser,
        *,
        question: str,
        conversation_context: str = "",
        clarification_answers: list[str] | None = None,
        skip_clarification: bool = False,
    ) -> ConsultationOutcome:
        answers = clarification_answers or []

        if self.connection_service is not None:
            status = self.connection_service.blocking_status()
            if status["blocked"]:
                return ConsultationOutcome(
                    status=ConsultationStatus.BLOCKED.value,
                    reasons=status["reasons"],
                    contact_admin=status.get("contact_admin"),
                )

        assembled_context = self._assemble_context(question, conversation_context, answers)

        if not skip_clarification and self._needs_clarification(question, conversation_context, answers):
            return ConsultationOutcome(
                status=ConsultationStatus.CLARIFYING.value,
                clarification_questions=list(CLARIFICATION_QUESTIONS),
                assembled_context=assembled_context,
            )

        return ConsultationOutcome(
            status=ConsultationStatus.READY_FOR_RETRIEVAL.value,
            assembled_context=assembled_context,
        )

    @staticmethod
    def _needs_clarification(question: str, conversation_context: str, answers: list[str]) -> bool:
        if answers:
            return False
        thin_question = len(question.split()) < 6
        no_context = not conversation_context.strip()
        return thin_question and no_context

    @staticmethod
    def _assemble_context(question: str, conversation_context: str, answers: list[str]) -> str:
        parts = [conversation_context.strip(), question.strip(), *[answer.strip() for answer in answers]]
        return "\n".join(part for part in parts if part)
