"""Owner-scoped evidence retrieval for Issue Trace answers."""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.file_enums import FileStage
from app.models.uploaded_file import UploadedFile
from app.schemas.conversation import TRACE_FIELD_ORDER, EvidenceLocator
from app.services.problem_determination import ProblemDetermination
from app.services.vector_indexer import get_vector_indexer

LOW_CONFIDENCE_THRESHOLD = 0.45
NO_RESULTS_THRESHOLD = 0.15


@dataclass(frozen=True)
class EvidenceCandidate:
    segment_id: str
    file_id: str
    file_name: str
    mime: str | None
    field_type: str
    content: str
    locator: EvidenceLocator
    confidence: float
    similarity: float


@dataclass(frozen=True)
class RetrievalResult:
    candidates_by_field: dict[str, list[EvidenceCandidate]]
    all_candidates: list[EvidenceCandidate]
    low_confidence: bool
    no_results: bool


def _confidence_from_similarity(similarity: float, field_match: bool) -> float:
    base = similarity
    if field_match:
        base = min(1.0, base + 0.1)
    return round(base, 4)


class EvidenceRetrievalService:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session
        self._indexer = get_vector_indexer()

    async def retrieve(
        self,
        *,
        owner_id: str,
        determination: ProblemDetermination,
        limit: int = 30,
    ) -> RetrievalResult:
        ready_files = await self._ready_files_for_owner(owner_id)
        ready_ids = {file.id: file for file in ready_files}
        if not ready_ids:
            return RetrievalResult(
                candidates_by_field={key: [] for key in TRACE_FIELD_ORDER},
                all_candidates=[],
                low_confidence=False,
                no_results=True,
            )

        scored = await self._indexer.search(
            owner_id=owner_id,
            query=determination.query_text,
            limit=limit,
        )

        seen: set[str] = set()
        candidates: list[EvidenceCandidate] = []
        for record, similarity in scored:
            if record.file_id not in ready_ids:
                continue
            if record.segment_id in seen:
                continue
            if similarity < NO_RESULTS_THRESHOLD:
                continue
            seen.add(record.segment_id)
            file = ready_ids[record.file_id]
            # Prefer DB segment locator when available.
            locator = await self._locator_for_segment(record.segment_id, owner_id)
            field_match = record.field_type in determination.filled_slots
            confidence = _confidence_from_similarity(similarity, field_match)
            candidates.append(
                EvidenceCandidate(
                    segment_id=record.segment_id,
                    file_id=record.file_id,
                    file_name=file.name,
                    mime=file.mime,
                    field_type=record.field_type if record.field_type in TRACE_FIELD_ORDER else "problem_description",
                    content=record.content,
                    locator=locator,
                    confidence=confidence,
                    similarity=round(similarity, 4),
                )
            )

        grouped: dict[str, list[EvidenceCandidate]] = defaultdict(list)
        for key in TRACE_FIELD_ORDER:
            grouped[key] = []
        for candidate in candidates:
            grouped[candidate.field_type].append(candidate)

        no_results = len(candidates) == 0
        max_confidence = max((item.confidence for item in candidates), default=0.0)
        low_confidence = (not no_results) and max_confidence < LOW_CONFIDENCE_THRESHOLD
        return RetrievalResult(
            candidates_by_field=dict(grouped),
            all_candidates=candidates,
            low_confidence=low_confidence,
            no_results=no_results,
        )

    async def _ready_files_for_owner(self, owner_id: str) -> list[UploadedFile]:
        stmt = (
            select(UploadedFile)
            .options(selectinload(UploadedFile.segments))
            .where(
                UploadedFile.owner_id == owner_id,
                UploadedFile.stage == FileStage.READY.value,
            )
        )
        result = await self._session.execute(stmt)
        return list(result.scalars().all())

    async def _locator_for_segment(self, segment_id: str, owner_id: str) -> EvidenceLocator:
        from app.models.software_issue_segment import SoftwareIssueSegment

        stmt = select(SoftwareIssueSegment).where(
            SoftwareIssueSegment.id == segment_id,
            SoftwareIssueSegment.owner_id == owner_id,
        )
        result = await self._session.execute(stmt)
        segment = result.scalar_one_or_none()
        if segment is None:
            return EvidenceLocator()
        return EvidenceLocator(page=segment.page, line=segment.line)
