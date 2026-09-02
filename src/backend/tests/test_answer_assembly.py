import os

os.environ.setdefault("JWT_SECRET", "test-secret-value-with-32-characters")

from search.answer import AnswerAssemblyService
from search.retrieval import RetrievedChunk


def chunk(field, text, similarity, file_id="file-1"):
    return RetrievedChunk(
        chunk_id=f"{file_id}:{field}",
        source_file_id=file_id,
        field_name=field,
        text=text,
        similarity=similarity,
    )


def test_structured_answer_has_15_fields_in_three_categories_with_sources():
    service = AnswerAssemblyService()
    answer = service.assemble(
        [
            chunk("problem_description", "App crashes on startup", 0.9),
            chunk("solution", "Guard the missing config key", 0.85),
            chunk("affected_version", "2.3.1", 0.82),
        ]
    )

    assert set(answer.categories) == {"problem_profile", "cause_scope", "resolution"}
    total_fields = sum(len(fields) for fields in answer.categories.values())
    assert total_fields == 15
    problem = next(field for field in answer.categories["problem_profile"] if field.name == "problem_description")
    assert problem.covered is True
    assert problem.sources[0]["source_file_id"] == "file-1"
    missing = next(field for field in answer.categories["cause_scope"] if field.name == "impact")
    assert missing.covered is False and missing.value is None
    # Summary highlights actionable fields.
    assert answer.summary["solution"] == "Guard the missing config key"


def test_high_confidence_band_and_answering_state():
    service = AnswerAssemblyService()
    answer = service.assemble(
        [chunk("problem_description", "x", 0.9), chunk("solution", "y", 0.9), chunk("verification", "z", 0.9)]
    )
    assert answer.confidence_band == "high"
    assert answer.state == "answering"
    assert answer.confidence == 90  # avg 0.9 * full weight (3 results) * 100
    # Inline trace carries field/value/source/similarity, ranked by similarity.
    assert answer.trace[0].similarity >= answer.trace[-1].similarity
    assert answer.trace[0].source_document == "file-1"


def test_low_confidence_triggers_low_state_and_band():
    service = AnswerAssemblyService()
    answer = service.assemble([chunk("problem_description", "x", 0.4), chunk("solution", "y", 0.5)])
    assert answer.confidence_band == "low"
    assert answer.state == "lowConfidence"


def test_no_results_state_when_no_chunks():
    service = AnswerAssemblyService()
    answer = service.assemble([])
    assert answer.state == "no_results"
    assert answer.confidence == 0
    # Still returns all 15 fields marked missing.
    total_fields = sum(len(fields) for fields in answer.categories.values())
    assert total_fields == 15
    assert all(not field.covered for fields in answer.categories.values() for field in fields)
