---
meta:
  type: boundary
  id: "o00-t20-new-issue-enrichment"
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
  artifact: "docs/workflow/tasks/o00/t20-new-issue-enrichment.md"
  interview: "not available"
  impact_report: "not available"
  upstream:
    - "docs/workflow/tasks/o00/plan.md"
    - "docs/workflow/tasks/o00/t17-structured-answer-trace.md"
    - "docs/workflow/tasks/o00/t19-ai-self-evaluation-history.md"
    - "docs/workflow/tasks/o00/t13-upload-processing-pipeline.md"
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
  source_artifacts: []
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/feedback_history.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t17-structured-answer-trace.md"
    - "docs/workflow/tasks/o00/t19-ai-self-evaluation-history.md"
    - "docs/workflow/tasks/o00/t13-upload-processing-pipeline.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected: []
---

# Boundary: task — o00-t20-new-issue-enrichment

## 1. Purpose

Controls source, tests, and evidence for New Issue creation, confirmation, Feedback History, and
enrichment-to-evidence handoff.

## 2. Scope

### In Scope

* New Issue modal (15 fields + query/answer/evidence), confirmation with ID, Feedback History,
  enrichment-to-evidence handoff.

### Out of Scope

* Chat History summaries (t19), rating input (t18).

## 3. Constraints

| Type | Constraint |
| ---- | ---------- |
| Fields | 15-field 3-category; document type `Issue`; no type/severity/status/source (FR-FEEDBACK-006). |
| Enrichment | Validated Issue becomes retrievable evidence (BA-FEEDBACK-001). |
| Consistency | Same RAG categories as answers/files (NFR-USE-001). |

## 4. Inputs

| Artifact | Required use |
| -------- | ------------ |
| Objective | Full product baseline delivery boundary. |
| Upstream artifact | t17 answer, t19 feedback, t13 indexing; SDS-CMP-009, CAS-MOD-007. |
| Interview record | not available |
| Impact report | not available |

## 5. Expected Output

| Output | Path | Trace IDs | Acceptance condition |
| ------ | ---- | --------- | -------------------- |
| New Issue + history | src/backend/feedback/issues/, frontend feedback issues | `FR-FEEDBACK-006` | New Issue/confirm/history tests pass. |
| Test code | src/backend/tests/test_new_issue.py | `FR-FEEDBACK-008` | Tests pass. |
| Evidence | docs/workflow/evidence/o00-t20-new-issue-enrichment.md | — | Test run recorded. |

## 6. Traceability Rules

* Preserve `refs.objective` and `refs.artifact`.
* Record upstream in `refs.upstream` and `relations.depends_on`.
* Introduce no new requirements beyond confirmed specifications.

### 6.1 Expected Trace IDs

* `FR-FEEDBACK-006`, `FR-FEEDBACK-007`, `FR-FEEDBACK-008`, `BA-FEEDBACK-001`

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
