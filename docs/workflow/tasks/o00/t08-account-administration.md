---
meta:
  type: task
  id: "o00-t08-account-administration"
  title: "Account administration"
  track: "requirement"
  status: "completed"
  complexity: "L"
  estimated_duration: "3-4 days"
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
  execution_boundary: "docs/workflow/boundaries/o00-t08-account-administration.md"
  evidence: "docs/workflow/evidence/o00-t08-account-administration.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/user_management.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t05-authorization-protected-routes.md"
    - "docs/workflow/tasks/o00/t06-audit-logging.md"
    - "docs/workflow/tasks/o00/t07-smtp-configuration.md"
  supersedes: []
  superseded_by: null
---

# Task: Account administration

> Implementation Task. Its Execution Task Boundary is separate from all specification Boundaries.

---

## 1. Purpose

After this task, admins manage the full account lifecycle — list/search accounts, create with
role, change role, activate/deactivate, unlock, reset passwords — with confirmation dialogs,
audit logging, and SMTP notifications, per `user_management.html` (SDS-CMP-003).

---

## 2. Boundary

### In Scope

* Account list with stats (total/active/inactive), search/filter by email/role/status.
* Create account, single-role assignment, activation state, manual unlock, password reset.
* Confirmation dialogs; account-change events to audit (t06) and notifications via SMTP (t07).
* User management screen per `user_management.html`.

### Out of Scope

* Login/session and status gate at login (t04); authorization mechanism (t05).

---

## 3. Must / Must Not

### Must

* Keep single-role model on assignment (FR-AUTH-006).
* Audit-log all account changes; require confirmation (FR-AUTH-010).

### Must Not

* Expose passwords; reset uses SMTP-delivered temporary credential/link (NFR-SEC-002).

## 4. Inputs

| Artifact | Source |
| -------- | ------ |
| Account admin component | docs/specs/sds.md (SDS-CMP-003) |
| Account requirements | docs/specs/srs.md (FR-AUTH-009/010/011) |
| User management screen | docs/design/user_management.html |

## 5. Outputs

| Artifact | Path |
| -------- | ---- |
| Account admin backend | src/backend/accounts/ |
| User management UI | src/frontend/src/features/admin/users/ |
| Test code | src/backend/tests/test_account_admin.py |
| Execution Task Boundary | docs/workflow/boundaries/o00-t08-account-administration.md |
| Evidence | docs/workflow/evidence/o00-t08-account-administration.md |

## 6. Acceptance Criteria

* [x] Admins list/search/filter accounts; stats cards show total/active/inactive.
* [x] Admins create accounts (email/password/role), change role, activate/deactivate, unlock, reset.
* [x] Account changes require confirmation and are audit-logged.
* [x] Notifications send via configured SMTP; screen matches `user_management.html`.

## 7. Test Plan

```
cd src/backend && pytest tests/test_account_admin.py
cd src/frontend && npm test -- features/admin/users
```

## 8. Notes

Consumes t06 audit and t07 SMTP; login-time status gate stays in t04.
