"""Seeds the accounts the Playwright workflow (`STS-TC-E2E-001`) signs in with.

Account creation as a product feature belongs to T03, so this is deliberately a
test-only entry point rather than an API route or a first-run bootstrap.

Usage: ``python -m tests.e2e_seed`` with ``SIA_DATA_DIR`` pointing at the E2E database.
"""

from __future__ import annotations

import sys

from app.api.dependencies import build_auth_session_service, build_user_repository
from app.core.config import Settings
from app.domain.identity import AccountStatus, UserRole
from app.persistence.sqlite import SqliteConnectionProvider

ADMIN_EMAIL = "wei.chen@example.com"
USER_EMAIL = "viewer.lee@example.com"
INACTIVE_EMAIL = "dormant.wu@example.com"
PASSWORD = "e2e-correct-horse-battery"


def seed() -> None:
    settings = Settings()

    # The accounts table is emptied rather than the data directory deleted: the backend
    # server is already running against this database by the time seeding happens, and
    # Windows will not let a locked SQLite file be removed.
    build_user_repository(settings)
    with SqliteConnectionProvider(settings).session() as connection:
        connection.execute("DELETE FROM user_preferences")
        connection.execute("DELETE FROM audit_events")
        connection.execute("DELETE FROM evidence_chunks")
        connection.execute("DELETE FROM uploaded_files")
        connection.execute("DELETE FROM feedback_records")
        connection.execute("DELETE FROM new_issues")
        connection.execute("DELETE FROM user_accounts")

    service = build_auth_session_service(settings)

    service.provision_account(
        email=ADMIN_EMAIL,
        password=PASSWORD,
        display_name="Wei Chen",
        role=UserRole.ADMIN,
    )
    service.provision_account(
        email=USER_EMAIL,
        password=PASSWORD,
        display_name="Viewer Lee",
        role=UserRole.USER,
    )
    service.provision_account(
        email="operator.e2e@example.com",
        password=PASSWORD,
        display_name="Operator",
        role=UserRole.USER,
    )
    service.provision_account(
        email=INACTIVE_EMAIL,
        password=PASSWORD,
        display_name="Dormant Wu",
        role=UserRole.USER,
        status=AccountStatus.INACTIVE,
    )


if __name__ == "__main__":
    seed()
    sys.stdout.write(f"seeded {ADMIN_EMAIL}, {USER_EMAIL}, {INACTIVE_EMAIL}\n")
