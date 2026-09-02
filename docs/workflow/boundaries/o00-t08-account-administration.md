---
meta:
  type: boundary
  id: "o00-t08-account-administration"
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
  artifact: "docs/workflow/tasks/o00/t08-account-administration.md"
  interview: "not available"
  impact_report: "not available"
  upstream:
    - "docs/workflow/tasks/o00/plan.md"
    - "docs/workflow/tasks/o00/t05-authorization-protected-routes.md"
    - "docs/workflow/tasks/o00/t06-audit-logging.md"
    - "docs/workflow/tasks/o00/t07-smtp-configuration.md"
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
  source_artifacts: []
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
  derived_from: []
  merged_from: []
trace_ids:
  expected: []
---

# Boundary: task — o00-t08-account-administration

## 1. Purpose

Controls source, tests, and evidence for account administration.

## 2. Scope

### In Scope

* Account list/search, create/role/status/unlock/reset, confirmation, audit + SMTP integration,
  user management screen.

### Out of Scope

* Login/status gate (t04), authorization mechanism (t05).

## 3. Constraints

| Type | Constraint |
| ---- | ---------- |
| Role | Single-role assignment (FR-AUTH-006). |
| Audit | Confirm + audit-log all changes (FR-AUTH-010). |
| Security | No plaintext password exposure (NFR-SEC-002). |

## 4. Inputs

| Artifact | Required use |
| -------- | ------------ |
| Objective | Full product baseline delivery boundary. |
| Upstream artifact | t05 authz, t06 audit, t07 SMTP; SDS-CMP-003. |
| Interview record | not available |
| Impact report | not available |

## 5. Expected Output

| Output | Path | Trace IDs | Acceptance condition |
| ------ | ---- | --------- | -------------------- |
| Account admin | src/backend/accounts/, frontend admin users | `FR-AUTH-010` | List/create/manage tests pass. |
| Test code | src/backend/tests/test_account_admin.py | `FR-AUTH-009` | Tests pass. |
| Evidence | docs/workflow/evidence/o00-t08-account-administration.md | — | Test run recorded. |

## 6. Traceability Rules

* Preserve `refs.objective` and `refs.artifact`.
* Record upstream in `refs.upstream` and `relations.depends_on`.
* Introduce no new requirements beyond confirmed specifications.

### 6.1 Expected Trace IDs

* `FR-AUTH-009`, `FR-AUTH-010`, `FR-AUTH-011`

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
