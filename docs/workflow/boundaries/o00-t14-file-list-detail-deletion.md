---
meta:
  type: boundary
  id: "o00-t14-file-list-detail-deletion"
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
  artifact: "docs/workflow/tasks/o00/t14-file-list-detail-deletion.md"
  interview: "not available"
  impact_report: "not available"
  upstream:
    - "docs/workflow/tasks/o00/plan.md"
    - "docs/workflow/tasks/o00/t12-file-upload-queue.md"
    - "docs/workflow/tasks/o00/t13-upload-processing-pipeline.md"
    - "docs/workflow/tasks/o00/t06-audit-logging.md"
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
  source_artifacts: []
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/file_list.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t12-file-upload-queue.md"
    - "docs/workflow/tasks/o00/t13-upload-processing-pipeline.md"
    - "docs/workflow/tasks/o00/t06-audit-logging.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected: []
---

# Boundary: task — o00-t14-file-list-detail-deletion

## 1. Purpose

Controls source, tests, and evidence for file persistence, list/detail, and soft deletion.

## 2. Scope

### In Scope

* File metadata persistence, list + search/filter, right-side detail panel, soft delete with
  30-day recovery + 90-day purge marker.

### Out of Scope

* Upload intake (t12), pipeline (t13), purge scheduler (t21).

## 3. Constraints

| Type | Constraint |
| ---- | ---------- |
| UI | Detail in list right-side panel, no separate page (FR-FILES-008). |
| Retention | 30-day recovery, 90-day purge marker (CON-DATA-001, CAS-CON-005). |
| Audit | Delete events to audit; confirmation required. |

## 4. Inputs

| Artifact | Required use |
| -------- | ------------ |
| Objective | Full product baseline delivery boundary. |
| Upstream artifact | t12/t13 files, t06 audit; SDS-CMP-005. |
| Interview record | not available |
| Impact report | not available |

## 5. Expected Output

| Output | Path | Trace IDs | Acceptance condition |
| ------ | ---- | --------- | -------------------- |
| File management | src/backend/files/management/, frontend files list | `FR-FILES-007` | List/detail/delete tests pass. |
| Test code | src/backend/tests/test_file_management.py | `FR-FILES-008` | Tests pass. |
| Evidence | docs/workflow/evidence/o00-t14-file-list-detail-deletion.md | — | Test run recorded. |

## 6. Traceability Rules

* Preserve `refs.objective` and `refs.artifact`.
* Record upstream in `refs.upstream` and `relations.depends_on`.
* Introduce no new requirements beyond confirmed specifications.

### 6.1 Expected Trace IDs

* `FR-FILES-004`, `FR-FILES-007`, `FR-FILES-008`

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
