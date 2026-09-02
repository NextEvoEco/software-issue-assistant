---
meta:
  type: boundary
  id: "o00-t03-frontend-app-shell"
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
  artifact: "docs/workflow/tasks/o00/t03-frontend-app-shell.md"
  interview: "not available"
  impact_report: "not available"
  upstream:
    - "docs/workflow/tasks/o00/plan.md"
    - "docs/specs/srs.md"
    - "docs/specs/cas.md"
    - "docs/design/ui-components.md"
  source_artifacts: []
  primary: "docs/workflow/tasks/o00/plan.md"
  related: []
relations:
  depends_on: []
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected: []
---

# Boundary: task — o00-t03-frontend-app-shell

## 1. Purpose

Controls source, tests, and evidence for the React + TypeScript SPA application shell.

## 2. Scope

### In Scope

* SPA shell, routing, route gating, navigation, i18n (9 locales + RTL), theme application,
  conversation-context scaffold, shared design primitives.

### Out of Scope

* Feature screens, backend logic, settings persistence (t11).

## 3. Constraints

| Type | Constraint |
| ---- | ---------- |
| Stack | React + TypeScript SPA, no SSR (CAS-CON-001). |
| Security | Role-derived UI is affordance only (CAS-MOD-001, NFR-SEC-001). |
| UI | Follows `docs/design/ui-components.md` (CON-UI-001). |

## 4. Inputs

| Artifact | Required use |
| -------- | ------------ |
| Objective | Full product baseline delivery boundary. |
| Upstream artifact | CAS shell modules; UI component contract. |
| Interview record | not available |
| Impact report | not available |

## 5. Expected Output

| Output | Path | Trace IDs | Acceptance condition |
| ------ | ---- | --------- | -------------------- |
| Frontend shell | src/frontend/src/app/ | `FR-UI-001` | Shell, routing, i18n, theme pass tests. |
| Test code | src/frontend/src/app/__tests__/shell.test.tsx | `FR-SETTINGS-004` | Tests pass. |
| Evidence | docs/workflow/evidence/o00-t03-frontend-app-shell.md | — | Test run recorded. |

## 6. Traceability Rules

* Preserve `refs.objective` and `refs.artifact`.
* Record upstream in `refs.upstream`.
* Introduce no new requirements beyond confirmed specifications.

### 6.1 Expected Trace IDs

* `FR-UI-001`, `FR-SETTINGS-004`, `FR-SETTINGS-005`, `CON-UI-001`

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
