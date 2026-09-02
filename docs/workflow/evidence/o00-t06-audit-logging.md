---
meta:
  type: evidence
  id: "o00-t06-audit-logging"
  title: "Audit & security logging"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Codex"
  execution_date: "2026-09-02"
  execution_time: "2026-09-02 14:00-14:15 +08:00"
  created: "2026-09-02"
  updated: "2026-09-02"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o00/t06-audit-logging.md"
  execution_boundary: "docs/workflow/boundaries/o00-t06-audit-logging.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/audit_log.html"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: Audit & security logging

---

## 1. Summary

Implemented and verified the `t06` audit boundary. Backend code now persists audit events with
timestamp, user, operation, result, IP address, and 90-day retention marker; login attempts emit audit
events; audit records are readable only by admins. Frontend code now includes an admin-only audit log
screen aligned to `docs/design/audit_log.html`.

---

## 2. Files Changed

| File                                                       | Change Type | Description                                                      |
| ---------------------------------------------------------- | ----------- | ---------------------------------------------------------------- |
| `src/backend/audit/__init__.py`                            | created     | Audit module exports.                                            |
| `src/backend/audit/models.py`                              | created     | Audit event data model.                                          |
| `src/backend/audit/service.py`                             | created     | Audit event persistence, retention marker, and admin read guard. |
| `src/backend/audit/router.py`                              | created     | Admin-only audit event listing API.                              |
| `src/backend/auth/router.py`                               | modified    | Recorded login success, failure, inactive, and locked attempts.  |
| `src/backend/app/main.py`                                  | modified    | Mounted audit service and router.                                |
| `src/backend/pyproject.toml`                               | modified    | Included audit package in package discovery.                     |
| `src/backend/tests/test_audit.py`                          | created     | Audit persistence and authorization tests.                       |
| `src/frontend/src/features/admin/audit/AuditLogScreen.tsx` | created     | Audit log screen with summary, filters, and event table.         |
| `src/frontend/src/app/AppShell.tsx`                        | modified    | Mounted audit screen behind admin-only navigation.               |
| `src/frontend/src/app/styles.css`                          | modified    | Added audit screen, stat, filter, table, and result styles.      |
| `docs/workflow/tasks/o00/t06-audit-logging.md`             | modified    | Marked task and acceptance criteria completed.                   |

---

## 3. Behavior Added

* Successful and failed login attempts are recorded as audit events.
* Inactive and locked login attempts are also recorded with distinct results.
* Audit records include timestamp, user ID/email when known, operation, result, IP address, and
  `retention_expires_at`.
* Admin users can read audit records through `/api/audit/events`.
* Normal users receive 403 when attempting to read audit records.
* The frontend renders an admin audit table with timestamp, user, action type, details, IP address,
  and result columns.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion                                                                    | Result | Notes                                                                              |
| ---------------------------------------------------------------------------- | ------ | ---------------------------------------------------------------------------------- |
| Successful and failed logins are recorded; account/role changes recorded.     | PASS   | Login events are emitted by auth router; role-change event is recorded via service. |
| Audit records include timestamp, user, operation, result, IP.                 | PASS   | Backend test verifies required event fields and IP values.                         |
| Only admins can read audit logs; user role is denied.                         | PASS   | Backend test verifies admin read and user 403 denial.                              |
| Audit log screen matches `audit_log.html`; records carry 90-day retention marker. | PASS | UI contains summary, filters, and table columns; backend computes retention marker. |

### Test Output

```text
cd src/backend && pytest tests/test_audit.py
2 passed

cd src/backend && pytest
25 passed

cd src/frontend && npm test
13 passed

cd src/frontend && npm run build
passed
```

### UI Design Verification

| Design Reference             | State / Check                     | Result | Evidence / Notes                                                        |
| ---------------------------- | --------------------------------- | ------ | ----------------------------------------------------------------------- |
| `docs/design/audit_log.html` | Admin-only audit screen           | PASS   | Audit nav is admin-only and mounts the audit log screen.                |
| `docs/design/audit_log.html` | Summary cards and filter controls | PASS   | Events, denied count, retention summary, search, and result filter render. |
| `docs/design/audit_log.html` | Event table columns               | PASS   | Timestamp, User, Action Type, Details, IP Address, Result render.       |

---

## 5. Known Limitations

* The purge scheduler is intentionally out of scope; `t21` owns deletion of expired audit records.
* Later feature tasks must call this audit boundary for their own domain events.

---

## 6. Next Suggested Task

**Next task:** `S05` from `docs/workflow/tasks/o00/plan.md`
**Context:** `t06` provides persisted audit event capture and admin-only read access for later admin,
file, and retention tasks.
