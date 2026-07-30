"""Assemble grounded Trace answers from retrieved evidence only."""

from __future__ import annotations

from app.schemas.conversation import (
    SECTION_FIELDS,
    SECTION_ORDER,
    AnswerResponse,
    AnswerSummary,
    Citation,
    NoResultsResponse,
    SourceRef,
    TraceEntry,
    TraceField,
    TraceSection,
    assert_no_g05_fields,
    empty_trace_tree,
)
from app.services.evidence_retrieval import EvidenceCandidate, RetrievalResult


class TraceAnswerAssembler:
    def assemble(self, retrieval: RetrievalResult) -> AnswerResponse | NoResultsResponse:
        if retrieval.no_results or not retrieval.all_candidates:
            response = NoResultsResponse()
            assert_no_g05_fields(response.model_dump())
            return response

        tree = self._build_tree(retrieval.candidates_by_field)
        sources = self._unique_sources(retrieval.all_candidates)
        summary = self._summary_from_tree(tree)
        overall = max(item.confidence for item in retrieval.all_candidates)
        response = AnswerResponse(
            lowConfidence=retrieval.low_confidence or overall < 0.45,
            summary=summary,
            sources=sources,
            tree=tree,
            overallConfidence=round(overall, 4),
        )
        self._assert_grounded(response)
        assert_no_g05_fields(response.model_dump())
        return response

    def _build_tree(
        self,
        candidates_by_field: dict[str, list[EvidenceCandidate]],
    ) -> list[TraceSection]:
        sections: list[TraceSection] = []
        for section_id in SECTION_ORDER:
            fields: list[TraceField] = []
            for key in SECTION_FIELDS[section_id]:
                entries: list[TraceEntry] = []
                for candidate in candidates_by_field.get(key, []):
                    citation = Citation(
                        segmentId=candidate.segment_id,
                        fileId=candidate.file_id,
                        fileName=candidate.file_name,
                        fieldType=candidate.field_type,
                        excerpt=candidate.content[:280],
                        locator=candidate.locator,
                        confidence=candidate.confidence,
                        similarity=candidate.similarity,
                    )
                    entries.append(
                        TraceEntry(
                            value=candidate.content,
                            sourceFileName=candidate.file_name,
                            citation=citation,
                            confidence=candidate.confidence,
                            similarity=candidate.similarity,
                        )
                    )
                fields.append(
                    TraceField(
                        key=key,
                        entries=entries,
                        empty=len(entries) == 0,
                    )
                )
            sections.append(TraceSection(id=section_id, fields=fields))  # type: ignore[arg-type]
        return sections

    def _unique_sources(self, candidates: list[EvidenceCandidate]) -> list[SourceRef]:
        seen: set[str] = set()
        sources: list[SourceRef] = []
        for candidate in candidates:
            if candidate.file_id in seen:
                continue
            seen.add(candidate.file_id)
            sources.append(
                SourceRef(
                    fileId=candidate.file_id,
                    fileName=candidate.file_name,
                    mime=candidate.mime,
                )
            )
        return sources

    def _summary_from_tree(self, tree: list[TraceSection]) -> AnswerSummary:
        values: dict[str, str] = {}
        for section in tree:
            for field in section.fields:
                if field.entries:
                    values[field.key] = field.entries[0].value
        return AnswerSummary(
            solution=values.get("solution"),
            affectedVersion=values.get("affected_version"),
            fixedVersion=values.get("fixed_version"),
        )

    def _assert_grounded(self, response: AnswerResponse) -> None:
        for section in response.tree:
            for field in section.fields:
                for entry in field.entries:
                    if not entry.citation.segmentId or not entry.citation.fileId:
                        raise ValueError("Ungrounded claim without citation")
                    if entry.value and not entry.citation.excerpt:
                        raise ValueError("Citation excerpt required for non-empty claim")
