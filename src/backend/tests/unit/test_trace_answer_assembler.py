"""Grounded Trace answer assembly tests."""

from __future__ import annotations

import pytest

from app.schemas.conversation import (
    TRACE_FIELD_ORDER,
    AnswerResponse,
    EvidenceLocator,
    NoResultsResponse,
    assert_no_g05_fields,
)
from app.services.evidence_retrieval import EvidenceCandidate, RetrievalResult
from app.services.trace_answer_assembler import TraceAnswerAssembler


def _candidate(
    *,
    field_type: str = "problem_description",
    content: str = "Login fails after upgrade",
    confidence: float = 0.8,
    similarity: float = 0.75,
) -> EvidenceCandidate:
    return EvidenceCandidate(
        segment_id="seg-1",
        file_id="file-1",
        file_name="auth.txt",
        mime="text/plain",
        field_type=field_type,
        content=content,
        locator=EvidenceLocator(page=1, line=2),
        confidence=confidence,
        similarity=similarity,
    )


def test_assembles_fixed_thirteen_fields_with_empty_placeholders() -> None:
    retrieval = RetrievalResult(
        candidates_by_field={
            key: ([_candidate(field_type=key)] if key == "problem_description" else [])
            for key in TRACE_FIELD_ORDER
        },
        all_candidates=[_candidate()],
        low_confidence=False,
        no_results=False,
    )
    response = TraceAnswerAssembler().assemble(retrieval)
    assert isinstance(response, AnswerResponse)
    keys = [field.key for section in response.tree for field in section.fields]
    assert keys == list(TRACE_FIELD_ORDER)
    empty_fields = [field for section in response.tree for field in section.fields if field.empty]
    assert len(empty_fields) == 12
    filled = next(
        field
        for section in response.tree
        for field in section.fields
        if field.key == "problem_description"
    )
    assert filled.entries[0].citation.fileName == "auth.txt"


def test_no_results_when_no_evidence() -> None:
    retrieval = RetrievalResult(
        candidates_by_field={key: [] for key in TRACE_FIELD_ORDER},
        all_candidates=[],
        low_confidence=False,
        no_results=True,
    )
    response = TraceAnswerAssembler().assemble(retrieval)
    assert isinstance(response, NoResultsResponse)
    assert response.type == "no_results"


def test_low_confidence_flag_from_retrieval() -> None:
    candidate = _candidate(confidence=0.2, similarity=0.2)
    retrieval = RetrievalResult(
        candidates_by_field={
            key: ([candidate] if key == "solution" else []) for key in TRACE_FIELD_ORDER
        },
        all_candidates=[candidate],
        low_confidence=True,
        no_results=False,
    )
    response = TraceAnswerAssembler().assemble(retrieval)
    assert isinstance(response, AnswerResponse)
    assert response.lowConfidence is True


def test_rejects_ungrounded_claim() -> None:
    assembler = TraceAnswerAssembler()
    candidate = _candidate()
    # Force an ungrounded mutation path via private assert.
    response = AnswerResponse(
        tree=assembler._build_tree(  # noqa: SLF001
            {key: ([candidate] if key == "solution" else []) for key in TRACE_FIELD_ORDER}
        ),
        overallConfidence=0.9,
        sources=[],
    )
    response.tree[0].fields[0].entries[0].citation.segmentId = ""
    with pytest.raises(ValueError, match="Ungrounded"):
        assembler._assert_grounded(response)  # noqa: SLF001


def test_assembled_payload_excludes_g05_fields() -> None:
    retrieval = RetrievalResult(
        candidates_by_field={
            key: ([_candidate(field_type=key)] if key == "solution" else [])
            for key in TRACE_FIELD_ORDER
        },
        all_candidates=[_candidate(field_type="solution", content="Clear browser cache")],
        low_confidence=False,
        no_results=False,
    )
    response = TraceAnswerAssembler().assemble(retrieval)
    assert_no_g05_fields(response.model_dump())
