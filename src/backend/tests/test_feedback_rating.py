import os

from fastapi.testclient import TestClient

os.environ.setdefault("JWT_SECRET", "test-secret-value-with-32-characters")

from app.main import create_app
from app.persistence import SQLiteDatabase, SQLiteRepository
from auth import AuthenticationService, JWTService
from feedback import FeedbackService


def make_client(tmp_path):
    repository = SQLiteRepository(SQLiteDatabase(tmp_path / "feedback.db"))
    auth_service = AuthenticationService(
        repository,
        JWTService("test-secret-value-with-32-characters", 60),
    )
    feedback_service = FeedbackService(repository)
    client = TestClient(create_app(auth_service=auth_service, feedback_service=feedback_service))
    return client, auth_service


def user_headers(client, auth_service):
    auth_service.create_user("user-1", "user@example.com", "password", role="user")
    token = client.post("/api/auth/login", json={"email": "user@example.com", "password": "password"}).json()["data"][
        "token"
    ]
    return {"Authorization": f"Bearer {token}"}


def test_rating_converts_five_star_half_to_ten_point_with_tags_and_comment(tmp_path):
    client, auth_service = make_client(tmp_path)
    headers = user_headers(client, auth_service)

    response = client.post(
        "/api/feedback",
        json={
            "answer_ref": "answer-1",
            "rating_stars": 4.5,
            "tags": ["relevant", "actionable"],
            "comment": "Clear and actionable.",
        },
        headers=headers,
    )
    feedback = response.json()["data"]["feedback"]

    assert response.status_code == 200
    assert feedback["rating_stars"] == 4.5
    assert feedback["rating_ten"] == 9.0
    assert feedback["tags"] == ["relevant", "actionable"]
    assert feedback["comment"] == "Clear and actionable."


def test_submit_requires_a_rating(tmp_path):
    client, auth_service = make_client(tmp_path)
    headers = user_headers(client, auth_service)

    response = client.post("/api/feedback", json={"answer_ref": "answer-1", "tags": ["relevant"]}, headers=headers)
    assert response.status_code == 422
    assert "rating is required" in response.json()["error"]["message"].lower()


def test_invalid_rating_and_unknown_tags_are_rejected(tmp_path):
    client, auth_service = make_client(tmp_path)
    headers = user_headers(client, auth_service)

    bad_rating = client.post("/api/feedback", json={"answer_ref": "a", "rating_stars": 4.3}, headers=headers)
    bad_tag = client.post(
        "/api/feedback",
        json={"answer_ref": "a", "rating_stars": 4.0, "tags": ["totally-made-up"]},
        headers=headers,
    )

    assert bad_rating.status_code == 422
    assert bad_tag.status_code == 422


def test_comment_is_optional(tmp_path):
    client, auth_service = make_client(tmp_path)
    headers = user_headers(client, auth_service)

    response = client.post("/api/feedback", json={"answer_ref": "a", "rating_stars": 3.0}, headers=headers)
    feedback = response.json()["data"]["feedback"]
    assert feedback["rating_ten"] == 6.0
    assert feedback["comment"] is None
    assert feedback["tags"] == []
