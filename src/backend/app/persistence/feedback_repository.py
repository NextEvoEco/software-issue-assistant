"""Feedback records and New Issue enrichment (`FR-FEEDBACK-005`, `FR-FEEDBACK-008`)."""

from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Any

from app.domain.feedback import (
    FeedbackRecord,
    IssueWorkflowStatus,
    NewIssueRecord,
    SelfEvalStatus,
    SelfEvaluation,
    issue_fields_from_values,
)
from app.persistence.schema import ensure_schema
from app.persistence.sqlite import SqliteConnectionProvider


@dataclass(frozen=True, slots=True)
class IssueQuery:
    q: str | None = None
    creator_id: str | None = None
    status: IssueWorkflowStatus | None = None
    min_fields: int | None = None
    max_fields: int | None = None


def _parse_timestamp(value: str) -> datetime:
    parsed = datetime.fromisoformat(value)
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=UTC)


def _evaluation(row: Any) -> SelfEvaluation | None:
    if row["relevance"] is None:
        return None
    return SelfEvaluation(
        relevance=int(row["relevance"]),
        accuracy=int(row["accuracy"]),
        completeness=int(row["completeness"]),
        traceability=int(row["traceability"]),
        actionability=int(row["actionability"]),
    )


def _row_to_feedback(row: Any) -> FeedbackRecord:
    tags = tuple(part for part in str(row["tags"] or "").split(",") if part)
    return FeedbackRecord(
        id=str(row["id"]),
        created_at=_parse_timestamp(str(row["created_at"])),
        actor_id=str(row["actor_id"]),
        actor_email=str(row["actor_email"]),
        actor_name=str(row["actor_name"]),
        stars=float(row["stars"]),
        rating_10=float(row["rating_10"]),
        tags=tags,
        comment=str(row["comment"]) if row["comment"] else None,
        query=str(row["query"]),
        answer_summary=str(row["answer_summary"]),
        self_eval_status=SelfEvalStatus(str(row["self_eval_status"])),
        self_eval_error=str(row["self_eval_error"]) if row["self_eval_error"] else None,
        evaluation=_evaluation(row),
    )


def _row_to_issue(row: Any) -> NewIssueRecord:
    raw = json.loads(str(row["fields_json"] or "{}"))
    values = {str(key): (str(value) if value is not None else None) for key, value in raw.items()}
    return NewIssueRecord(
        id=str(row["id"]),
        created_at=_parse_timestamp(str(row["created_at"])),
        actor_id=str(row["actor_id"]),
        actor_email=str(row["actor_email"]),
        actor_name=str(row["actor_name"]),
        query=str(row["query"]),
        answer_summary=str(row["answer_summary"]),
        linked_evidence=str(row["linked_evidence"] or ""),
        fields=issue_fields_from_values(values),
        status=IssueWorkflowStatus(str(row["status"])),
        file_id=str(row["file_id"]) if row["file_id"] else None,
        document_type=str(row["document_type"] or "issue"),
    )


class SqliteFeedbackRepository:
    def __init__(self, connections: SqliteConnectionProvider) -> None:
        self._connections = connections

    def initialize(self) -> None:
        with self._connections.session() as connection:
            ensure_schema(connection)

    def save_feedback(self, record: FeedbackRecord) -> FeedbackRecord:
        scores = record.evaluation.scores() if record.evaluation else {}
        with self._connections.session() as connection:
            connection.execute(
                """
                INSERT INTO feedback_records (
                    id, created_at, actor_id, actor_email, actor_name, stars, rating_10,
                    tags, comment, query, answer_summary, self_eval_status, self_eval_error,
                    relevance, accuracy, completeness, traceability, actionability
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    record.id,
                    record.created_at.isoformat(),
                    record.actor_id,
                    record.actor_email,
                    record.actor_name,
                    record.stars,
                    record.rating_10,
                    ",".join(record.tags),
                    record.comment,
                    record.query,
                    record.answer_summary,
                    record.self_eval_status.value,
                    record.self_eval_error,
                    scores.get("relevance"),
                    scores.get("accuracy"),
                    scores.get("completeness"),
                    scores.get("traceability"),
                    scores.get("actionability"),
                ),
            )
        return record

    def list_feedback(self) -> tuple[FeedbackRecord, ...]:
        with self._connections.session() as connection:
            rows = connection.execute(
                "SELECT * FROM feedback_records ORDER BY created_at DESC"
            ).fetchall()
        return tuple(_row_to_feedback(row) for row in rows)

    def save_issue(self, record: NewIssueRecord) -> NewIssueRecord:
        payload = {item.field_id: item.value for item in record.fields}
        coverage = ",".join(item.field_id for item in record.fields if item.value)
        with self._connections.session() as connection:
            connection.execute(
                """
                INSERT INTO new_issues (
                    id, created_at, actor_id, actor_email, actor_name, query, answer_summary,
                    linked_evidence, fields_json, status, file_id, coverage, document_type
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(id) DO UPDATE SET
                    status = excluded.status,
                    file_id = excluded.file_id,
                    coverage = excluded.coverage,
                    fields_json = excluded.fields_json,
                    linked_evidence = excluded.linked_evidence,
                    answer_summary = excluded.answer_summary
                """,
                (
                    record.id,
                    record.created_at.isoformat(),
                    record.actor_id,
                    record.actor_email,
                    record.actor_name,
                    record.query,
                    record.answer_summary,
                    record.linked_evidence,
                    json.dumps(payload),
                    record.status.value,
                    record.file_id,
                    coverage,
                    record.document_type,
                ),
            )
        return record

    def next_issue_id(self, when: datetime) -> str:
        prefix = f"ISS-{when.strftime('%Y%m%d')}-"
        with self._connections.session() as connection:
            row = connection.execute(
                "SELECT COUNT(*) AS n FROM new_issues WHERE id LIKE ?",
                (f"{prefix}%",),
            ).fetchone()
        sequential = int(row["n"] if row is not None else 0) + 1
        return f"{prefix}{sequential:03d}"

    def list_issues(self, query: IssueQuery) -> tuple[NewIssueRecord, ...]:
        clauses: list[str] = []
        params: list[object] = []
        if query.q:
            clauses.append(
                "(id LIKE ? COLLATE NOCASE OR query LIKE ? COLLATE NOCASE "
                "OR actor_name LIKE ? COLLATE NOCASE OR actor_email LIKE ? COLLATE NOCASE)"
            )
            like = f"%{query.q}%"
            params.extend([like, like, like, like])
        if query.creator_id:
            clauses.append("actor_id = ?")
            params.append(query.creator_id)
        if query.status is not None:
            clauses.append("status = ?")
            params.append(query.status.value)
        coverage_sql = (
            "(LENGTH(coverage) - LENGTH(REPLACE(coverage, ',', ''))"
            " + CASE WHEN coverage = '' THEN 0 ELSE 1 END)"
        )
        if query.min_fields is not None:
            clauses.append(f"{coverage_sql} >= ?")
            params.append(query.min_fields)
        if query.max_fields is not None:
            clauses.append(f"{coverage_sql} <= ?")
            params.append(query.max_fields)
        where = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        with self._connections.session() as connection:
            rows = connection.execute(
                f"SELECT * FROM new_issues {where} ORDER BY created_at DESC",
                params,
            ).fetchall()
        return tuple(_row_to_issue(row) for row in rows)

    def get_issue(self, issue_id: str) -> NewIssueRecord | None:
        with self._connections.session() as connection:
            row = connection.execute(
                "SELECT * FROM new_issues WHERE id = ?",
                (issue_id,),
            ).fetchone()
        return _row_to_issue(row) if row is not None else None
