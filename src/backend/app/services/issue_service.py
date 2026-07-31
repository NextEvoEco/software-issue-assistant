"""Structured issue preview and create services."""

from __future__ import annotations

import json
from typing import Any

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.feedback_enums import ISSUE_SEVERITIES, ISSUE_STATUSES, ISSUE_TYPES
from app.repositories.feedback_repository import AnswerRepository, IssueRepository
from app.schemas.conversation import SECTION_FIELDS, SECTION_ORDER
from app.services.audit_service import log_event

TRACE_FIELD_KEYS: tuple[str, ...] = tuple(
    key for section in SECTION_ORDER for key in SECTION_FIELDS[section]
)


def _empty_fields() -> dict[str, str]:
    return {key: "" for key in TRACE_FIELD_KEYS}


def _fields_from_answer(payload: dict[str, Any]) -> dict[str, str]:
    fields = _empty_fields()
    for section in payload.get("tree") or []:
        for field in section.get("fields") or []:
            key = field.get("key")
            if key not in fields:
                continue
            texts: list[str] = []
            for entry in field.get("entries") or []:
                text = entry.get("value") or entry.get("text") or entry.get("content")
                if text:
                    texts.append(str(text))
            fields[key] = "\n".join(texts)
    return fields


def _evidence_from_answer(payload: dict[str, Any]) -> list[dict[str, Any]]:
    evidence: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()

    def _add(file_id: str, segment_id: str, file_name: Any, excerpt: Any) -> None:
        key = (file_id, segment_id)
        if not file_id or key in seen:
            return
        seen.add(key)
        evidence.append(
            {
                "fileId": file_id,
                "segmentId": segment_id or None,
                "fileName": file_name,
                "excerpt": excerpt,
            }
        )

    for source in payload.get("sources") or []:
        _add(
            str(source.get("fileId") or ""),
            str(source.get("segmentId") or ""),
            source.get("fileName") or source.get("name"),
            source.get("excerpt") or source.get("snippet"),
        )

    for section in payload.get("tree") or []:
        for field in section.get("fields") or []:
            for entry in field.get("entries") or []:
                citation = entry.get("citation") or {}
                _add(
                    str(citation.get("fileId") or ""),
                    str(citation.get("segmentId") or ""),
                    citation.get("fileName") or entry.get("sourceFileName"),
                    citation.get("excerpt"),
                )
    return evidence


def _source_from_answer(payload: dict[str, Any], query: str) -> dict[str, Any]:
    sources = payload.get("sources") or []
    primary = sources[0] if sources else {}
    return {
        "query": query,
        "answerType": payload.get("type"),
        "fileName": primary.get("fileName") or primary.get("name"),
        "fileId": primary.get("fileId"),
        "segmentCount": len(sources),
        "lowConfidence": bool(payload.get("lowConfidence")),
    }


class IssueService:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session
        self._answers = AnswerRepository(session)
        self._issues = IssueRepository(session)

    async def preview(self, *, owner_id: str, answer_id: str) -> dict:
        answer, payload = await self._load_supported_answer(owner_id, answer_id)
        fields = _fields_from_answer(payload)
        title = (payload.get("summary") or {}).get("headline") or payload.get("title") or answer.query[:120]
        return {
            "answerId": answer.id,
            "title": str(title)[:255],
            "type": "bug",
            "severity": "medium",
            "status": "open",
            "source": _source_from_answer(payload, answer.query),
            "fields": fields,
            "evidence": _evidence_from_answer(payload),
            "query": answer.query,
            "answerSnapshot": payload,
        }

    async def create(
        self,
        *,
        owner_id: str,
        answer_id: str,
        title: str,
        issue_type: str,
        severity: str,
        status_value: str,
        fields: dict[str, str],
        idempotency_key: str | None,
    ) -> dict:
        if issue_type not in ISSUE_TYPES:
            raise HTTPException(status_code=422, detail="Invalid issue type")
        if severity not in ISSUE_SEVERITIES:
            raise HTTPException(status_code=422, detail="Invalid severity")
        if status_value not in ISSUE_STATUSES:
            raise HTTPException(status_code=422, detail="Invalid status")
        if not title.strip():
            raise HTTPException(status_code=422, detail="title is required")

        if idempotency_key:
            existing = await self._issues.get_by_idempotency(owner_id, idempotency_key)
            if existing is not None:
                return self._serialize(existing)

        answer, payload = await self._load_supported_answer(owner_id, answer_id)
        # Server-owned references — ignore any client-supplied evidence/source.
        source = _source_from_answer(payload, answer.query)
        evidence = _evidence_from_answer(payload)
        normalized_fields = _empty_fields()
        for key in TRACE_FIELD_KEYS:
            if key in fields:
                normalized_fields[key] = str(fields[key])[:4000]

        public_id = await self._issues.next_public_id()
        issue = await self._issues.create(
            public_id=public_id,
            owner_id=owner_id,
            answer_id=answer.id,
            title=title.strip()[:255],
            issue_type=issue_type,
            severity=severity,
            status=status_value,
            source_json=json.dumps(source),
            fields_json=json.dumps(normalized_fields),
            evidence_json=json.dumps(evidence),
            query_snapshot=answer.query,
            answer_snapshot=answer.response_json,
            idempotency_key=idempotency_key,
        )
        await log_event(
            self._session,
            action="issue_created",
            user_id=owner_id,
            details={"issueId": issue.public_id, "answerId": answer.id},
        )
        await self._session.commit()
        return self._serialize(issue)

    async def _load_supported_answer(self, owner_id: str, answer_id: str):
        answer = await self._answers.get_by_id(answer_id, owner_id)
        if answer is None:
            raise HTTPException(status_code=404, detail="Answer not found")
        if answer.response_type != "Software Issue Assistant":
            raise HTTPException(
                status_code=400,
                detail="Issues can only be created from supported Software Issue Assistant answers",
            )
        try:
            payload = json.loads(answer.response_json)
        except json.JSONDecodeError as exc:
            raise HTTPException(status_code=500, detail="Answer snapshot is corrupt") from exc
        if not isinstance(payload, dict):
            raise HTTPException(status_code=500, detail="Answer snapshot is corrupt")
        return answer, payload

    def _serialize(self, issue) -> dict:
        return {
            "id": issue.public_id,
            "internalId": issue.id,
            "answerId": issue.answer_id,
            "title": issue.title,
            "type": issue.issue_type,
            "severity": issue.severity,
            "status": issue.status,
            "source": json.loads(issue.source_json),
            "fields": json.loads(issue.fields_json),
            "evidence": json.loads(issue.evidence_json),
            "query": issue.query_snapshot,
            "createdAt": issue.created_at.isoformat() if issue.created_at else None,
        }
