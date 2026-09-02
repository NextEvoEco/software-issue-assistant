---
meta:
  type: task
  id: "o00-t06-audit-logging"
  title: "Audit & security logging"
  track: "requirement"
  status: "completed"
  complexity: "S"
  estimated_duration: "1-2 days"
  source: "o00 task plan"
  author: human user
  generate: AI Model
  created: "2026-09-02"
  updated: "2026-09-02"
  owner_role: "software-engineer"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  execution_boundary: "docs/workflow/boundaries/o00-t06-audit-logging.md"
  evidence: "docs/workflow/evidence/o00-t06-audit-logging.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/audit_log.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t02-persistence-retrieval-foundation.md"
    - "docs/workflow/tasks/o00/t04-user-login-session.md"
  supersedes: []
  superseded_by: null
---

# Task: Audit & security logging

> Implementation Task. Its Execution Task Boundary is separate from all specification Boundaries.

---

## 1. Purpose

After this task, the system records login attempts, account/role changes, and key admin
operations as audit records (timestamp, user, operation, result, IP), readable admin-only, with a
90-day retention marker — the shared audit boundary other tasks emit events to.

---

## 2. Boundary

### In Scope

* Audit event capture API + persistence; admin-only read-only access.
* Audit log screen per `audit_log.html`.
* 90-day retention lifecycle marker (purge job itself is t21).

### Out of Scope

* Emitting events from features (each feature calls this boundary) and the purge scheduler (t21).

---

## 3. Must / Must Not

### Must

* Record timestamp, user, operation type, result, IP (FR-AUTH-007).
* Restrict reads to admin; deny user role (FR-AUTH-007).

### Must Not

* Record User-Agent or non-essential device fingerprints.

## 4. Inputs

| Artifact | Source |
| -------- | ------ |
| Audit requirement | docs/specs/srs.md (FR-AUTH-007, CON-DATA-001) |
| Retention constraint | docs/specs/cas.md (CAS-CON-005) |
| Audit screen | docs/design/audit_log.html |

## 5. Outputs

| Artifact | Path |
| -------- | ---- |
| Audit backend | src/backend/audit/ |
| Audit log UI | src/frontend/src/features/admin/audit/ |
| Test code | src/backend/tests/test_audit.py |
| Execution Task Boundary | docs/workflow/boundaries/o00-t06-audit-logging.md |
| Evidence | docs/workflow/evidence/o00-t06-audit-logging.md |

## 6. Acceptance Criteria

* [x] Successful and failed logins are recorded; account/role changes recorded.
* [x] Audit records include timestamp, user, operation, result, IP.
* [x] Only admins can read audit logs; user role is denied.
* [x] Audit log screen matches `audit_log.html`; records carry 90-day retention marker.

## 7. Test Plan

```
cd src/backend && pytest tests/test_audit.py
```

## 8. Notes

t04 (login), t08 (account admin), and file operations (t14) emit events here; t21 purges them.
