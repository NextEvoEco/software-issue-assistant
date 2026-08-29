"""Shared fixtures for the backend test suite."""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.core.config import Settings
from app.domain.consultation import Clarification
from app.domain.feedback import SelfEvaluation
from app.domain.health import ComponentHealth, HealthState
from app.domain.identity import UserAccount, UserRole
from app.domain.mail import MailDeliveryError, SmtpCredentials
from app.persistence.audit_repository import SqliteAuditRecorder
from app.persistence.sqlite import SqliteConnectionProvider
from app.services.auth_session import AuthSessionService

BACKEND_ROOT = Path(__file__).resolve().parents[1]
APP_ROOT = BACKEND_ROOT / "app"
REPO_ROOT = BACKEND_ROOT.parents[1]


class FakeAiProvider:
    """Test double for the OpenAI adapter.

    Its presence is the point: services accept anything satisfying the protocol, so no
    test and no feature module needs a real provider client.
    """

    def __init__(self, *, configured: bool = False, fail_evaluation: bool = False) -> None:
        self._configured = configured
        self.fail_evaluation = fail_evaluation

    @property
    def configured(self) -> bool:
        return self._configured

    def suggest_clarification(
        self, question: str, history: tuple[str, ...]
    ) -> Clarification | None:
        del question, history
        return None

    def evaluate_answer(
        self,
        *,
        query: str,
        answer_summary: str,
        field_ids: tuple[str, ...],
    ) -> SelfEvaluation | None:
        del query, answer_summary, field_ids
        if self.fail_evaluation:
            raise RuntimeError("self-evaluation adapter failed")
        return SelfEvaluation(
            relevance=8,
            accuracy=8,
            completeness=7,
            traceability=9,
            actionability=8,
        )

    def check_health(self) -> ComponentHealth:
        state = HealthState.READY if self._configured else HealthState.NOT_CONFIGURED
        return ComponentHealth("ai_provider", state, "test double")


class FakeMailSender:
    """Test double for the SMTP adapter."""

    def __init__(self, *, configured: bool = False, fail: bool = False) -> None:
        self._configured = configured
        self.fail = fail
        self.sent: list[dict[str, str]] = []
        self.tested_with: str | None = None

    @property
    def configured(self) -> bool:
        return self._configured

    def use_credentials(self, credentials: SmtpCredentials) -> None:
        self._configured = bool(credentials.host)

    def send(self, *, to: str, subject: str, body: str) -> None:
        if self.fail or not self._configured:
            raise MailDeliveryError("smtp refused")
        self.sent.append({"to": to, "subject": subject, "body": body})

    def test_connection(self, *, recipient: str | None = None) -> None:
        if self.fail or not self._configured:
            raise MailDeliveryError("smtp refused")
        self.tested_with = recipient
        if recipient:
            self.send(to=recipient, subject="test", body="test")

    def check_health(self) -> ComponentHealth:
        state = HealthState.READY if self._configured else HealthState.NOT_CONFIGURED
        return ComponentHealth("mail_sender", state, "test double")


@pytest.fixture
def settings(tmp_path: Path) -> Settings:
    return Settings(
        data_dir=tmp_path / "var",
        session_secret="test-secret-that-is-at-least-32-bytes-long",
        session_ttl_minutes=60,
    )


@pytest.fixture
def audit(settings: Settings) -> SqliteAuditRecorder:
    recorder = SqliteAuditRecorder(SqliteConnectionProvider(settings))
    recorder.initialize()
    return recorder


@pytest.fixture
def mail() -> FakeMailSender:
    return FakeMailSender(configured=True)


@pytest.fixture
def auth_service(settings: Settings, audit: SqliteAuditRecorder) -> AuthSessionService:
    from app.api import dependencies

    return dependencies.build_auth_session_service(settings, audit=audit)


@pytest.fixture
def client(
    settings: Settings,
    auth_service: AuthSessionService,
    audit: SqliteAuditRecorder,
    mail: FakeMailSender,
) -> Iterator[TestClient]:
    from app.api import dependencies
    from app.main import create_app

    users = dependencies.build_user_repository(settings)
    application = create_app(settings)
    application.dependency_overrides[dependencies.get_foundation_health_service] = lambda: (
        dependencies.build_foundation_health_service(settings)
    )
    application.dependency_overrides[dependencies.get_auth_session_service] = lambda: auth_service
    application.dependency_overrides[dependencies.get_account_admin_service] = lambda: (
        dependencies.build_account_admin_service(settings, users=users, audit=audit, mail=mail)
    )
    application.dependency_overrides[dependencies.get_audit_log_service] = lambda: (
        dependencies.build_audit_log_service(settings, audit=audit)
    )
    application.dependency_overrides[dependencies.get_smtp_settings_service] = lambda: (
        dependencies.build_smtp_settings_service(settings, mail=mail, audit=audit)
    )
    application.dependency_overrides[dependencies.get_personal_settings_service] = lambda: (
        dependencies.build_personal_settings_service(settings, users=users)
    )
    application.dependency_overrides[dependencies.get_file_lifecycle_service] = lambda: (
        dependencies.build_file_lifecycle_service(settings, audit=audit)
    )
    application.dependency_overrides[dependencies.get_consultation_service] = lambda: (
        dependencies.build_consultation_service(settings)
    )
    application.dependency_overrides[dependencies.get_feedback_enrichment_service] = lambda: (
        dependencies.build_feedback_enrichment_service(
            settings,
            ai=FakeAiProvider(configured=True),
            files=dependencies.build_file_lifecycle_service(settings, audit=audit),
        )
    )
    with TestClient(application) as test_client:
        yield test_client


ADMIN_PASSWORD = "correct-horse-battery"
USER_PASSWORD = "another-good-secret"


@pytest.fixture
def admin_account(auth_service: AuthSessionService) -> UserAccount:
    return auth_service.provision_account(
        email="wei.chen@example.com",
        password=ADMIN_PASSWORD,
        display_name="Wei Chen",
        role=UserRole.ADMIN,
    )


@pytest.fixture
def user_account(auth_service: AuthSessionService) -> UserAccount:
    return auth_service.provision_account(
        email="viewer.lee@example.com",
        password=USER_PASSWORD,
        display_name="Viewer Lee",
        role=UserRole.USER,
    )


def sign_in(client: TestClient, email: str, password: str) -> str:
    response = client.post("/api/auth/login", json={"email": email, "password": password})
    assert response.status_code == 200, response.text
    return str(response.json()["token"])


def auth_header(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}
