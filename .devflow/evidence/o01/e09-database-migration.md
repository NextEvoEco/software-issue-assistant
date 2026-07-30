# Evidence: Database Migration

**ID:** o01-e09-database-migration
**Task Ref:** `.devflow/tasks/o01/t09-database-migration.md`
**Executed By:** Cursor
**Execution Date:** 2026-07-30
**Status:** completed
**UI Design Refs:** not applicable

---

## 1. Summary

Added Alembic configuration and `001_init_auth_tables` migration creating users, roles, user_roles, permissions, role_permissions, audit_log, token_blacklist, and password_reset_tokens with seed roles/permissions. Verified upgrade and downgrade locally.

---

## 2. Files Changed

| File                                                   | Change Type | Description         |
| ------------------------------------------------------ | ----------- | ------------------- |
| `src/backend/alembic.ini`                              | created     | Alembic config      |
| `src/backend/alembic/env.py`                           | created     | Async migration env |
| `src/backend/alembic/versions/001_init_auth_tables.py` | created     | Initial auth schema |

---

## 3. Behavior Added

* `alembic upgrade head` / `downgrade base` for auth schema
* Default roles and permissions seeded in migration

---

## 4. Test Results

| Criterion      | Result | Notes                         |
| -------------- | ------ | ----------------------------- |
| Tables created | PASS   | upgrade head                  |
| Up/down works  | PASS   | upgrade → downgrade → upgrade |
| Indexes/FKs    | PASS   | defined in migration          |
| Seed data      | PASS   | roles + permissions           |

---

## 5. Known Limitations

* App lifespan still calls `create_all` as a safety net for empty local DBs
* Permissions ORM models not yet exposed in application code

---

## 6. Next Suggested Task

**Next task:** `t10-local-testing-validation`
