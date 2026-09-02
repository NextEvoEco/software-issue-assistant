from __future__ import annotations

from dataclasses import dataclass, field

from files.pipeline import RAG_CATEGORIES
from search.retrieval import RetrievedChunk

# Fields highlighted in the answer summary when supported by evidence.
SUMMARY_FIELDS = ["solution", "affected_version", "fixed_version"]

LOW_CONFIDENCE_THRESHOLD = 0.6
HIGH_CONFIDENCE_THRESHOLD = 0.8
FULL_WEIGHT_RESULT_COUNT = 3


@dataclass(frozen=True)
class AnswerField:
    name: str
    covered: bool
    value: str | None
    sources: list[dict] = field(default_factory=list)


@dataclass(frozen=True)
class TraceBlock:
    field_name: str
    value: str
    source_document: str
    similarity: float


@dataclass(frozen=True)
class StructuredAnswer:
    state: str
    confidence: int
    confidence_band: str
    categories: dict[str, list[AnswerField]]
    summary: dict[str, str]
    trace: list[TraceBlock]


class AnswerAssemblyService:
    """Structured Problem Trace answer assembly (t17).

    Assembles retrieved evidence into a 15-field / 3-category answer with per-field source
    references, computes confidence from average similarity + result-count weighting, determines the
    answer state, and produces inline trace blocks. Retrieval (t16) supplies the chunks.
    """

    def assemble(self, chunks: list[RetrievedChunk]) -> StructuredAnswer:
        if not chunks:
            return StructuredAnswer(
                state="no_results",
                confidence=0,
                confidence_band="low",
                categories=self._empty_categories(),
                summary={},
                trace=[],
            )

        by_field: dict[str, list[RetrievedChunk]] = {}
        for chunk in chunks:
            by_field.setdefault(chunk.field_name, []).append(chunk)

        categories = self._build_categories(by_field)

        similarities = [chunk.similarity for chunk in chunks]
        average_similarity = sum(similarities) / len(similarities)
        count_weight = min(len(chunks) / FULL_WEIGHT_RESULT_COUNT, 1.0)
        confidence = round(average_similarity * count_weight * 100)
        band = self._band(average_similarity)
        state = "lowConfidence" if average_similarity < LOW_CONFIDENCE_THRESHOLD else "answering"

        summary = {
            field_name: by_field[field_name][0].text
            for field_name in SUMMARY_FIELDS
            if field_name in by_field
        }

        trace = [
            TraceBlock(
                field_name=chunk.field_name,
                value=chunk.text,
                source_document=chunk.source_file_id,
                similarity=chunk.similarity,
            )
            for chunk in sorted(chunks, key=lambda item: item.similarity, reverse=True)
        ]

        return StructuredAnswer(
            state=state,
            confidence=confidence,
            confidence_band=band,
            categories=categories,
            summary=summary,
            trace=trace,
        )

    @staticmethod
    def _band(average_similarity: float) -> str:
        if average_similarity > HIGH_CONFIDENCE_THRESHOLD:
            return "high"
        if average_similarity >= LOW_CONFIDENCE_THRESHOLD:
            return "medium"
        return "low"

    @staticmethod
    def _build_categories(by_field: dict[str, list[RetrievedChunk]]) -> dict[str, list[AnswerField]]:
        categories: dict[str, list[AnswerField]] = {}
        for category, fields in RAG_CATEGORIES.items():
            category_fields = []
            for name in fields:
                matches = by_field.get(name, [])
                if matches:
                    category_fields.append(
                        AnswerField(
                            name=name,
                            covered=True,
                            value=matches[0].text,
                            sources=[
                                {
                                    "source_file_id": match.source_file_id,
                                    "chunk_id": match.chunk_id,
                                    "similarity": match.similarity,
                                }
                                for match in matches
                            ],
                        )
                    )
                else:
                    category_fields.append(AnswerField(name=name, covered=False, value=None))
            categories[category] = category_fields
        return categories

    @staticmethod
    def _empty_categories() -> dict[str, list[AnswerField]]:
        return {
            category: [AnswerField(name=name, covered=False, value=None) for name in fields]
            for category, fields in RAG_CATEGORIES.items()
        }
