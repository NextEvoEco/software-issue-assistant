"""STS-TC-UNIT-006 - feedback rating conversion and self-evaluation state."""

from __future__ import annotations

from app.api import dependencies
from app.core.config import Settings
from app.domain.feedback import SelfEvalStatus, parse_stars, stars_to_ten
from app.domain.identity import IdentityContext, UserAccount
from app.persistence.audit_repository import SqliteAuditRecorder

from .conftest import FakeAiProvider


def _actor(account: UserAccount) -> IdentityContext:
    return IdentityContext(
        user_id=account.id,
        email=account.email,
        display_name=account.display_name,
        role=account.role,
    )


def test_half_star_rating_converts_to_ten_point_scale() -> None:
    assert parse_stars(4.5) == 4.5
    assert stars_to_ten(4.5) == 9.0
    assert parse_stars(4.2) == 4.0
    assert parse_stars(0) is None
    assert parse_stars(5.5) is None


def test_submit_feedback_keeps_record_when_self_evaluation_fails(
    settings: Settings, audit: SqliteAuditRecorder, user_account: UserAccount
) -> None:
    service = dependencies.build_feedback_enrichment_service(
        settings,
        ai=FakeAiProvider(configured=True, fail_evaluation=True),
        files=dependencies.build_file_lifecycle_service(settings, audit=audit),
    )
    outcome = service.submit_feedback(
        _actor(user_account),
        stars=3.5,
        tags=("Helpful", "Needs more detail"),
        comment="Missing the fixed version",
        query="why did checkout fail",
        answer_summary="pool exhaustion",
        field_ids=("solution",),
    )
    assert outcome.succeeded
    assert outcome.value is not None
    assert outcome.value.rating_10 == 7.0
    assert outcome.value.tags == ("Helpful", "Needs more detail")
    assert outcome.value.comment == "Missing the fixed version"
    assert outcome.value.self_eval_status is SelfEvalStatus.FAILED
    assert outcome.value.evaluation is None
    assert outcome.value.self_eval_error


def test_submit_feedback_stores_five_self_evaluation_dimensions(
    settings: Settings, audit: SqliteAuditRecorder, user_account: UserAccount
) -> None:
    service = dependencies.build_feedback_enrichment_service(
        settings,
        ai=FakeAiProvider(configured=True),
        files=dependencies.build_file_lifecycle_service(settings, audit=audit),
    )
    outcome = service.submit_feedback(
        _actor(user_account),
        stars=4.0,
        tags=("Answer accurate",),
        comment=None,
        query="checkout 502",
        answer_summary="raise the pool",
        field_ids=("solution", "affected_version"),
    )
    assert outcome.value is not None
    assert outcome.value.self_eval_status is SelfEvalStatus.COMPLETED
    assert outcome.value.evaluation is not None
    scores = outcome.value.evaluation.scores()
    assert set(scores) == {
        "relevance",
        "accuracy",
        "completeness",
        "traceability",
        "actionability",
    }
    assert all(0 <= value <= 10 for value in scores.values())
