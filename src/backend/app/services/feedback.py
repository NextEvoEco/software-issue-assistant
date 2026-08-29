"""Feedback submission, Chat History, and New Issue handoff (`SDS-CMP-009`)."""

from __future__ import annotations

import uuid
from collections import Counter
from collections.abc import Callable
from datetime import UTC, datetime, timedelta

from app.adapters.contracts import AiProvider
from app.domain.feedback import (
    QUICK_TAGS,
    ChatHistorySummary,
    FeedbackRecord,
    IssueHistorySummary,
    IssueWorkflowStatus,
    NewIssueRecord,
    SelfEvalStatus,
    issue_fields_from_values,
    issue_markdown,
    parse_stars,
    stars_to_ten,
)
from app.domain.files import DocumentType
from app.domain.identity import IdentityContext
from app.domain.results import Outcome, OutcomeStatus
from app.persistence.feedback_repository import IssueQuery, SqliteFeedbackRepository
from app.services.file_lifecycle import FileLifecycleService

Clock = Callable[[], datetime]


def utc_now() -> datetime:
    return datetime.now(tz=UTC)


class FeedbackEnrichmentService:
    def __init__(
        self,
        *,
        store: SqliteFeedbackRepository,
        ai: AiProvider,
        files: FileLifecycleService,
        clock: Clock = utc_now,
    ) -> None:
        self._store = store
        self._ai = ai
        self._files = files
        self._clock = clock

    def submit_feedback(
        self,
        actor: IdentityContext,
        *,
        stars: float,
        tags: tuple[str, ...],
        comment: str | None,
        query: str,
        answer_summary: str,
        field_ids: tuple[str, ...],
    ) -> Outcome[FeedbackRecord]:
        parsed = parse_stars(stars)
        if parsed is None:
            return Outcome.failure(
                OutcomeStatus.VALIDATION_FAILURE,
                "Choose a 5-star rating in half-star steps.",
            )
        unknown = [tag for tag in tags if tag not in QUICK_TAGS]
        if unknown:
            return Outcome.failure(
                OutcomeStatus.VALIDATION_FAILURE,
                "One or more feedback tags are not recognised.",
            )
        if not query.strip() or not answer_summary.strip():
            return Outcome.failure(
                OutcomeStatus.VALIDATION_FAILURE,
                "Feedback must include the related question and answer.",
            )

        evaluation = None
        status = SelfEvalStatus.FAILED
        error: str | None = "AI self-evaluation is unavailable."
        try:
            evaluation = self._ai.evaluate_answer(
                query=query,
                answer_summary=answer_summary,
                field_ids=field_ids,
            )
            if evaluation is not None:
                status = SelfEvalStatus.COMPLETED
                error = None
        except Exception as caught:  # noqa: BLE001 - failure is a record state, not a lost submit
            error = str(caught) or error

        record = FeedbackRecord(
            id=f"FB-{uuid.uuid4().hex[:10]}",
            created_at=self._clock(),
            actor_id=actor.user_id,
            actor_email=actor.email,
            actor_name=actor.display_name,
            stars=parsed,
            rating_10=stars_to_ten(parsed),
            tags=tags,
            comment=comment.strip() if comment and comment.strip() else None,
            query=query.strip(),
            answer_summary=answer_summary.strip(),
            self_eval_status=status,
            self_eval_error=error,
            evaluation=evaluation,
        )
        return Outcome.success(self._store.save_feedback(record))

    def chat_history(self) -> ChatHistorySummary:
        items = self._store.list_feedback()
        issues = self._store.list_issues(IssueQuery())
        rated = [item.rating_10 for item in items]
        completed = [item.evaluation for item in items if item.evaluation is not None]
        tag_counts: Counter[str] = Counter()
        for item in items:
            tag_counts.update(item.tags)
        dimension_averages = {
            name: round(sum(getattr(ev, name) for ev in completed) / len(completed), 1)
            if completed
            else 0.0
            for name in (
                "relevance",
                "accuracy",
                "completeness",
                "traceability",
                "actionability",
            )
        }
        return ChatHistorySummary(
            average_rating=round(sum(rated) / len(rated), 1) if rated else 0.0,
            rated_count=len(items),
            low_score_count=sum(1 for score in rated if score < 6.0),
            new_issues_created=len(issues),
            dimension_averages=dimension_averages,
            tag_counts=dict(tag_counts),
            weekly_trend=_weekly_trend(items, self._clock()),
            items=items,
        )

    def create_issue(
        self,
        actor: IdentityContext,
        *,
        query: str,
        answer_summary: str,
        linked_evidence: str,
        fields: dict[str, str | None],
    ) -> Outcome[NewIssueRecord]:
        if not query.strip():
            return Outcome.failure(
                OutcomeStatus.VALIDATION_FAILURE,
                "New Issue needs the source query.",
            )
        now = self._clock()
        record = NewIssueRecord(
            id=self._store.next_issue_id(now),
            created_at=now,
            actor_id=actor.user_id,
            actor_email=actor.email,
            actor_name=actor.display_name,
            query=query.strip(),
            answer_summary=answer_summary.strip(),
            linked_evidence=linked_evidence.strip(),
            fields=issue_fields_from_values(fields),
            status=IssueWorkflowStatus.OPEN,
        )
        saved = self._store.save_issue(record)
        handed = self._handoff(actor, saved)
        return Outcome.success(handed)

    def issue_history(
        self,
        actor: IdentityContext,
        *,
        q: str | None = None,
        creator: str | None = None,
        status: str | None = None,
        min_fields: int | None = None,
        max_fields: int | None = None,
    ) -> IssueHistorySummary:
        workflow = None
        if status:
            try:
                workflow = IssueWorkflowStatus(status)
            except ValueError:
                workflow = None
        creator_id = actor.user_id if creator == "me" else creator
        filtered = self._store.list_issues(
            IssueQuery(
                q=q,
                creator_id=creator_id if creator == "me" else None,
                status=workflow,
                min_fields=min_fields,
                max_fields=max_fields,
            )
        )
        if creator and creator not in {"me", ""}:
            filtered = tuple(
                item
                for item in filtered
                if creator.lower()
                in {item.actor_email.lower(), item.actor_name.lower(), item.actor_id}
            )
        all_issues = self._store.list_issues(IssueQuery())
        return IssueHistorySummary(
            created_by_me=sum(1 for item in all_issues if item.actor_id == actor.user_id),
            team_count=len(all_issues),
            open_count=sum(1 for item in all_issues if item.status is IssueWorkflowStatus.OPEN),
            fields_captured=sum(item.covered_count for item in all_issues),
            items=filtered,
        )

    def _handoff(self, actor: IdentityContext, record: NewIssueRecord) -> NewIssueRecord:
        payload = issue_markdown(record).encode("utf-8")
        outcome = self._files.intake(
            actor,
            file_name=f"{record.id}.md",
            content_type="text/markdown",
            payload=payload,
            document_type=DocumentType.ISSUE,
        )
        if not outcome.succeeded or outcome.value is None:
            return record
        linked = NewIssueRecord(
            id=record.id,
            created_at=record.created_at,
            actor_id=record.actor_id,
            actor_email=record.actor_email,
            actor_name=record.actor_name,
            query=record.query,
            answer_summary=record.answer_summary,
            linked_evidence=record.linked_evidence,
            fields=record.fields,
            status=IssueWorkflowStatus.LINKED,
            file_id=outcome.value.file.id,
            document_type=DocumentType.ISSUE.value,
        )
        return self._store.save_issue(linked)


def _weekly_trend(
    items: tuple[FeedbackRecord, ...], now: datetime
) -> tuple[tuple[str, float], ...]:
    days = [(now.date() - timedelta(days=offset)) for offset in range(6, -1, -1)]
    buckets: dict[str, list[float]] = {day.isoformat(): [] for day in days}
    for item in items:
        key = item.created_at.date().isoformat()
        if key in buckets:
            buckets[key].append(item.rating_10)
    return tuple(
        (day, round(sum(scores) / len(scores), 1) if scores else 0.0)
        for day, scores in buckets.items()
    )
