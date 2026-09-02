---
meta:
  type: boundary
  id: "o00-t21-retention-purge-lifecycle"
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
  artifact: "docs/workflow/tasks/o00/t21-retention-purge-lifecycle.md"
  interview: "not available"
  impact_report: "not available"
  upstream:
    - "docs/workflow/tasks/o00/plan.md"
    - "docs/workflow/tasks/o00/t06-audit-logging.md"
    - "docs/workflow/tasks/o00/t14-file-list-detail-deletion.md"
    - "docs/specs/srs.md"
    - "docs/specs/cas.md"
    - "docs/specs/sds.md"
  source_artifacts: []
  primary: "docs/workflow/tasks/o00/plan.md"
  related: []
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t06-audit-logging.md"
    - "docs/workflow/tasks/o00/t14-file-list-detail-deletion.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected: []
---

# Boundary: task — o00-t21-retention-purge-lifecycle

## 1. Purpose

Controls source, tests, and evidence for the retention and purge lifecycle job.

## 2. Scope

### In Scope

* Audit 90-day retention, file 30-day recovery + 90-day purge (SQLite + ChromaDB), scheduled job.

### Out of Scope

* Audit capture (t06), file soft-delete UI/markers (t14).

## 3. Constraints

| Type | Constraint |
| ---- | ---------- |
| Retention | 90-day audit; 30-day recovery; 90-day purge (CON-DATA-001, CAS-CON-005). |
| Centralization | Domain lifecycle state, not ad hoc cleanup. |

## 4. Inputs

| Artifact | Required use |
| -------- | ------------ |
| Objective | Full product baseline delivery boundary. |
| Upstream artifact | t06 audit markers, t14 file markers; SDS-FLOW-005. |
| Interview record | not available |
| Impact report | not available |

## 5. Expected Output

| Output | Path | Trace IDs | Acceptance condition |
| ------ | ---- | --------- | -------------------- |
| Retention/purge job | src/backend/retention/ | `CON-DATA-001` | Retention/recovery/purge tests pass. |
| Test code | src/backend/tests/test_retention_purge.py | `FR-FILES-008` | Tests pass. |
| Evidence | docs/workflow/evidence/o00-t21-retention-purge-lifecycle.md | — | Test run recorded. |

## 6. Traceability Rules

* Preserve `refs.objective` and `refs.artifact`.
* Record upstream in `refs.upstream` and `relations.depends_on`.
* Introduce no new requirements beyond confirmed specifications.

### 6.1 Expected Trace IDs

* `CON-DATA-001`, `FR-AUTH-007`, `FR-FILES-008`

## 7. Open Questions

| # | Question | Owner | Status |
| - | -------- | ----- | ------ |
| 1 | Scheduler mechanism (cron/APScheduler/etc.) decided during implementation. | software-engineer | open |

## 8. Confirmation

**Confirmed by:** user
**Confirmed at:** 2026-09-02

> Signature: Confirmed by user on 2026-09-02; o00 task plan and all 22 Execution Task Boundaries approved for execution.

## 9. Change Control

Execution Task Boundary confirmed 2026-09-02. A confirmed boundary must not be silently expanded; changes require re-confirmation and marking downstream artifacts for review.
