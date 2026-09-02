---
meta:
  type: task
  id: "o00-t05-authorization-protected-routes"
  title: "Authorization & protected routes"
  track: "requirement"
  status: "completed"
  complexity: "M"
  estimated_duration: "2 days"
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
  execution_boundary: "docs/workflow/boundaries/o00-t05-authorization-protected-routes.md"
  evidence: "docs/workflow/evidence/o00-t05-authorization-protected-routes.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/forbidden.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t04-user-login-session.md"
  supersedes: []
  superseded_by: null
---

# Task: Authorization & protected routes

> Implementation Task. Its Execution Task Boundary is separate from all specification Boundaries.

---

## 1. Purpose

After this task, backend APIs enforce single-role (`admin`/`user`) authorization, protected
frontend routes redirect unauthenticated users to `/login`, and unauthorized access returns 403
with a forbidden screen — the shared authorization mechanism every later feature reuses
(SDS-CMP-002, CAS-CON-003).

---

## 2. Boundary

### In Scope

* Backend authorization dispatch and single-role model (`admin`/`user`), enforced per protected op.
* 403 semantics + forbidden screen (required role, current role, return, contact admin).
* Frontend protected-route gating and admin-only navigation visibility (affordance).
* Current-user ownership enforcement primitive for personal data (FR-SETTINGS-007).

### Out of Scope

* Login/session issuance (t04) and account role assignment UI (t08).

---

## 3. Must / Must Not

### Must

* Enforce authorization at the API/service boundary, not frontend-only (NFR-SEC-001, CAS-CON-003).
* Keep one account to one role at a time (FR-AUTH-006).

### Must Not

* Rely on hidden UI controls for access control.

## 4. Inputs

| Artifact | Source |
| -------- | ------ |
| Authorization component | docs/specs/sds.md (SDS-CMP-002) |
| Security constraint | docs/specs/cas.md (CAS-CON-003), srs (NFR-SEC-001) |
| Forbidden screen | docs/design/forbidden.html |

## 5. Outputs

| Artifact | Path |
| -------- | ---- |
| Authorization layer | src/backend/auth/authz/ |
| Route guards + forbidden UI | src/frontend/src/features/auth/ |
| Test code | src/backend/tests/test_authorization.py |
| Execution Task Boundary | docs/workflow/boundaries/o00-t05-authorization-protected-routes.md |
| Evidence | docs/workflow/evidence/o00-t05-authorization-protected-routes.md |

## 6. Acceptance Criteria

* [x] Protected backend APIs reject unauthorized requests; admin-only ops reject non-admins.
* [x] Unauthenticated users hitting protected pages redirect to `/login`.
* [x] Permission failures return 403; forbidden screen matches `forbidden.html`.
* [x] Personal-data ops enforce current-user ownership.
* [x] A user holds only one role at a time.

## 7. Test Plan

```
cd src/backend && pytest tests/test_authorization.py
cd src/frontend && npm test -- features/auth/route-guards
```

## 8. Notes

Provides the shared authorization dependency consumed by t07–t20 backend endpoints.
