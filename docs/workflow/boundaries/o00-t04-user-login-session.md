---
meta:
  type: boundary
  id: "o00-t04-user-login-session"
  target: "task"
  operation: "execution"
  requirements_baseline: "srs"
  input_requirements_baseline: "srs"
  output_requirements_baseline: "not_applicable"
  phase: "implementation"
  status: "confirmed"
  creation_method: "plan"
  author: human user
  generate: AI Model
  owner_role: "delivery-planner"
  created: "2026-09-02"
  updated: "2026-09-02"
refs:
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  artifact: "docs/workflow/tasks/o00/t04-user-login-session.md"
  interview: "not available"
  impact_report: "not available"
  upstream:
    - "docs/workflow/tasks/o00/plan.md"
    - "docs/workflow/tasks/o00/t01-backend-app-skeleton.md"
    - "docs/workflow/tasks/o00/t02-persistence-retrieval-foundation.md"
    - "docs/workflow/tasks/o00/t03-frontend-app-shell.md"
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
  source_artifacts: []
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/login.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t01-backend-app-skeleton.md"
    - "docs/workflow/tasks/o00/t02-persistence-retrieval-foundation.md"
    - "docs/workflow/tasks/o00/t03-frontend-app-shell.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected: []
---

# Boundary: task — o00-t04-user-login-session

## 1. Purpose

Controls source, tests, and evidence for login, JWT session, logout, and account-status gating.

## 2. Scope

### In Scope

* Login, bcrypt verification, JWT issuance/validation/expiry, logout confirmation, status gate,
  and the login/logout/locked screens.

### Out of Scope

* Cross-API authorization (t05), account administration (t08), audit persistence (t06).

## 3. Constraints

| Type | Constraint |
| ---- | ---------- |
| Security | Passwords hashed; no plaintext (FR-AUTH-005, NFR-SEC-002). |
| Session | JWT, no Redis (FR-AUTH-003, NFR-PORT-001). |
| UI | login/logout_confirmation/account_locked designs. |

## 4. Inputs

| Artifact | Required use |
| -------- | ------------ |
| Objective | Full product baseline delivery boundary. |
| Upstream artifact | t01-t03 foundation; SDS-CMP-001; FR-AUTH-001/002/003/005/011. |
| Interview record | not available |
| Impact report | not available |

## 5. Expected Output

| Output | Path | Trace IDs | Acceptance condition |
| ------ | ---- | --------- | -------------------- |
| Login/session | src/backend/auth/, src/frontend/src/features/auth/ | `FR-AUTH-001` | Login/logout/session/status tests pass. |
| Test code | src/backend/tests/test_login_session.py | `FR-AUTH-003` | Tests pass. |
| Evidence | docs/workflow/evidence/o00-t04-user-login-session.md | — | Test run recorded. |

## 6. Traceability Rules

* Preserve `refs.objective` and `refs.artifact`.
* Record upstream in `refs.upstream` and `relations.depends_on`.
* Introduce no new requirements beyond confirmed specifications.

### 6.1 Expected Trace IDs

* `FR-AUTH-001`, `FR-AUTH-002`, `FR-AUTH-003`, `FR-AUTH-005`, `FR-AUTH-011`, `NFR-SEC-002`

## 7. Open Questions

| # | Question | Owner | Status |
| - | -------- | ----- | ------ |
| 1 | — | — | resolved |

## 8. Confirmation

**Confirmed by:** user
**Confirmed at:** 2026-09-02

> Signature: Confirmed by user on 2026-09-02; o00 task plan and all 22 Execution Task Boundaries approved for execution.

## 9. Change Control

Execution Task Boundary confirmed 2026-09-02. A confirmed boundary must not be silently expanded; changes require re-confirmation and marking downstream artifacts for review.
