"""STS-TC-UNIT-005 - Problem Trace answer model mapping."""

from __future__ import annotations

from app.domain.consultation import (
    AnswerState,
    ScoredChunk,
    assemble_answer,
    confidence_percent,
    looks_incomplete,
)
from app.domain.files import EvidenceChunk


def _chunk(field_id: str, text: str, similarity: float) -> ScoredChunk:
    return ScoredChunk(
        chunk=EvidenceChunk(
            id=field_id,
            file_id="f1",
            fields=(field_id,),
            text=text,
            source_file="ISS.md",
            location="L1",
            vector_id=field_id,
        ),
        similarity=similarity,
    )


def test_assemble_answer_maps_fifteen_fields_and_three_categories() -> None:
    scored = (
        _chunk("problem_description", "cluster failover", 0.9),
        _chunk("solution", "raise the pool", 0.85),
        _chunk("affected_version", "2.4.1", 0.8),
        _chunk("fixed_version", "2.4.2", 0.8),
    )
    answer = assemble_answer("why did the cluster fail", scored)
    assert answer.state is AnswerState.ANSWERING
    assert len(answer.fields) == 15
    categories = {item.category.value for item in answer.fields}
    assert categories == {"Problem Profile", "Cause & Scope", "Resolution"}
    covered = {item.field_id: item for item in answer.fields if item.covered}
    assert covered["problem_description"].source_file == "ISS.md"
    assert covered["problem_description"].location == "L1"
    assert "solution" in covered
    missing = [item.field_id for item in answer.fields if not item.covered]
    assert "observed_symptoms" in missing
    assert answer.confidence == confidence_percent(answer.avg_similarity, 4)
    assert answer.avg_similarity >= 0.8


def test_low_similarity_and_empty_retrieval_states() -> None:
    weak = assemble_answer("mystery", (_chunk("impact", "unknown", 0.4),))
    assert weak.state is AnswerState.LOW_CONFIDENCE
    empty = assemble_answer("mystery", ())
    assert empty.state is AnswerState.NO_RESULTS
    assert empty.confidence == 0
    assert all(not item.covered for item in empty.fields)


def test_short_questions_look_incomplete() -> None:
    assert looks_incomplete("help") is True
    assert looks_incomplete("the checkout API returns 502 during peak load") is False
