"""STS-TC-INT-007 - self-hosted, local-first infrastructure boundary.

Verifies that structured data, file content, and the vector index stay inside local
boundaries, that AI and mail are reached only through adapters, and that no unapproved
external infrastructure is required.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from app.adapters.contracts import AiProvider, FileStorage, MailSender, VectorIndex
from app.adapters.file_storage import LocalFileStorageAdapter
from app.adapters.openai_provider import OpenAiProviderAdapter
from app.adapters.smtp_mailer import SmtpMailerAdapter
from app.adapters.vector_index import ChromaVectorIndexAdapter
from app.core.config import Settings
from app.domain.health import HealthState
from app.domain.mail import MailDeliveryError
from app.persistence.sqlite import SqliteConnectionProvider
from app.services.foundation_health import FoundationHealthService

from .conftest import APP_ROOT, REPO_ROOT, FakeAiProvider, FakeMailSender

FORBIDDEN_RUNTIME_PACKAGES = (
    "redis",
    "hiredis",
    "celery",
    "sendgrid",
    "mailgun",
    "postmark",
    "boto3",
    "next",
    "nuxt",
)


def test_sqlite_session_opens_without_any_feature_schema(settings: Settings) -> None:
    provider = SqliteConnectionProvider(settings)

    with provider.session() as connection:
        tables = connection.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table'"
        ).fetchall()

    assert tables == []
    assert provider.path.is_file()
    assert provider.path.is_relative_to(settings.data_dir)


def test_sqlite_round_trip_stays_in_the_local_boundary(settings: Settings) -> None:
    provider = SqliteConnectionProvider(settings)

    with provider.session() as connection:
        connection.execute("CREATE TABLE probe (value TEXT NOT NULL)")
        connection.execute("INSERT INTO probe (value) VALUES (?)", ("local-first",))

    with provider.session() as connection:
        stored = connection.execute("SELECT value FROM probe").fetchone()

    assert stored["value"] == "local-first"


def test_file_storage_writes_and_reads_back_through_its_own_boundary(
    settings: Settings,
) -> None:
    storage = LocalFileStorageAdapter(settings)
    payload = b"problem trace evidence"

    key = storage.write("uploads/sample.txt", payload)

    assert storage.exists(key)
    assert storage.read(key) == payload
    assert (storage.root / "uploads" / "sample.txt").is_file()

    storage.delete(key)
    assert not storage.exists(key)


def test_file_storage_rejects_keys_that_escape_the_storage_root(settings: Settings) -> None:
    storage = LocalFileStorageAdapter(settings)

    with pytest.raises(ValueError):
        storage.write("../escaped.txt", b"nope")


def test_vector_index_opens_a_collection_agnostic_connection(settings: Settings) -> None:
    index = ChromaVectorIndexAdapter(settings)

    index.connect()

    assert index.collection_names() == ()
    assert Path(settings.vector_store_path).is_dir()


def test_ai_and_mail_adapters_exist_and_report_configuration_state(
    settings: Settings,
) -> None:
    ai = OpenAiProviderAdapter(settings)
    mail = SmtpMailerAdapter(settings)

    assert ai.configured is False
    assert mail.configured is False
    assert ai.check_health().state is HealthState.NOT_CONFIGURED
    assert mail.check_health().state is HealthState.NOT_CONFIGURED


def test_ai_and_mail_access_requires_configuration_rather_than_defaults(
    settings: Settings,
) -> None:
    with pytest.raises(RuntimeError):
        OpenAiProviderAdapter(settings).client()

    with pytest.raises(MailDeliveryError):
        SmtpMailerAdapter(settings).open_connection()


def test_adapters_satisfy_their_protocols(settings: Settings) -> None:
    assert isinstance(LocalFileStorageAdapter(settings), FileStorage)
    assert isinstance(ChromaVectorIndexAdapter(settings), VectorIndex)
    assert isinstance(OpenAiProviderAdapter(settings), AiProvider)
    assert isinstance(SmtpMailerAdapter(settings), MailSender)
    assert isinstance(FakeAiProvider(), AiProvider)
    assert isinstance(FakeMailSender(), MailSender)


def test_service_reaches_external_services_only_through_adapter_doubles(
    settings: Settings,
) -> None:
    service = FoundationHealthService(
        application="test",
        version="0.0.0",
        structured_storage=SqliteConnectionProvider(settings),
        file_storage=LocalFileStorageAdapter(settings),
        vector_index=ChromaVectorIndexAdapter(settings),
        ai_provider=FakeAiProvider(configured=True),
        mail_sender=FakeMailSender(configured=True),
    )

    outcome = service.inspect()

    assert outcome.succeeded
    assert outcome.value is not None
    states = {item.name: item for item in outcome.value.components}
    assert states["ai_provider"].detail == "test double"
    assert states["mail_sender"].detail == "test double"
    assert outcome.value.ready


def test_runtime_manifest_declares_no_unapproved_infrastructure() -> None:
    requirements = (REPO_ROOT / "requirements.txt").read_text(encoding="utf-8").lower()
    declared = {
        line.split("==")[0].split("[")[0].strip()
        for line in requirements.splitlines()
        if line.strip() and not line.startswith("#")
    }

    assert declared.isdisjoint(FORBIDDEN_RUNTIME_PACKAGES)


def test_no_backend_module_imports_an_unapproved_infrastructure_client() -> None:
    offenders = [
        path.relative_to(APP_ROOT).as_posix()
        for path in APP_ROOT.rglob("*.py")
        for forbidden in ("import redis", "import celery", "import boto3")
        if forbidden in path.read_text(encoding="utf-8")
    ]

    assert offenders == []
