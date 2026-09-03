import os

from fastapi.testclient import TestClient

os.environ.setdefault("JWT_SECRET", "test-secret-value-with-32-characters")

from app.main import create_app
from app.persistence import SQLiteDatabase, SQLiteRepository
from auth import AuthenticationService, JWTService
from feedback import ChatHistoryService, FeedbackService, HeuristicSelfEvaluator
from feedback.models import SELF_EVAL_DIMENSIONS


def make_client(tmp_path):
    repository = SQLiteRepository(SQLiteDatabase(tmp_path / "history.db"))
    auth_service = AuthenticationService(
        repository,
        JWTService("test-secret-value-with-32-characters", 60),
    )
    feedback_service = FeedbackService(repository, self_evaluator=HeuristicSelfEvaluator())
    history_service = ChatHistoryService(repository)
    client = TestClient(
        create_app(
            auth_service=auth_service,
            feedback_service=feedback_service,
            history_service=history_service,
        )
    )
    return client, auth_service, history_service


def user_headers(client, auth_service):
    auth_service.create_user("user-1", "user@example.com", "password", role="user")
    token = client.post("/api/auth/login", json={"email": "user@example.com", "password": "password"}).json()["data"][
        "token"
    ]
    return {"Authorization": f"Bearer {token}"}


def submit(client, headers, answer_ref, stars):
    return client.post(
        "/api/feedback",
        json={"answer_ref": answer_ref, "rating_stars": stars, "tags": ["relevant"]},
        headers=headers,
    )


def test_feedback_submission_triggers_self_evaluation_across_five_dimensions(tmp_path):
    client, auth_service, _history = make_client(tmp_path)
    headers = user_headers(client, auth_service)

    feedback = submit(client, headers, "answer-1", 4.0).json()["data"]["feedback"]
    self_eval = feedback["self_eval"]

    assert set(self_eval) == set(SELF_EVAL_DIMENSIONS)
    assert all(0 <= score <= 10 for score in self_eval.values())


def test_chat_history_reports_average_counts_and_dimension_trends(tmp_path):
    client, auth_service, _history = make_client(tmp_path)
    headers = user_headers(client, auth_service)

    submit(client, headers, "answer-1", 5.0)  # 10/10
    submit(client, headers, "answer-2", 4.0)  # 8/10
    submit(client, headers, "answer-3", 2.0)  # 4/10 -> low scoring

    summary = client.get("/api/feedback/chat-history", headers=headers).json()["data"]

    assert summary["rated_count"] == 3
    assert summary["average_rating_ten"] == round((10 + 8 + 4) / 3, 1)
    assert summary["low_scoring_count"] == 1
    assert summary["new_issues_created"] == 0  # New Issue creation is t20
    assert set(summary["dimension_trends"]) == set(SELF_EVAL_DIMENSIONS)
    assert all(0 <= value <= 10 for value in summary["dimension_trends"].values())
    assert len(summary["records"]) == 3


def test_feedback_record_persists_rating_tags_comment_and_self_eval(tmp_path):
    client, auth_service, _history = make_client(tmp_path)
    headers = user_headers(client, auth_service)

    client.post(
        "/api/feedback",
        json={"answer_ref": "answer-1", "rating_stars": 3.5, "tags": ["relevant", "actionable"], "comment": "ok"},
        headers=headers,
    )
    record = client.get("/api/feedback/chat-history", headers=headers).json()["data"]["records"][0]

    assert record["rating_ten"] == 7.0
    assert record["tags"] == ["relevant", "actionable"]
    assert record["comment"] == "ok"
    assert record["self_eval"] is not None
