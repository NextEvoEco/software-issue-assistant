---
meta:
  type: boundary
  id: "o00-t17-structured-answer-trace"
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
  artifact: "docs/workflow/tasks/o00/t17-structured-answer-trace.md"
  interview: "not available"
  impact_report: "not available"
  upstream:
    - "docs/workflow/tasks/o00/plan.md"
    - "docs/workflow/tasks/o00/t15-problem-input-clarification.md"
    - "docs/workflow/tasks/o00/t16-retrieval-matching.md"
    - "docs/workflow/tasks/o00/t09-llm-provider-model-configuration.md"
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
  source_artifacts: []
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/issue_trace_chat.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t15-problem-input-clarification.md"
    - "docs/workflow/tasks/o00/t16-retrieval-matching.md"
    - "docs/workflow/tasks/o00/t09-llm-provider-model-configuration.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected: []
---

# Boundary: task — o00-t17-structured-answer-trace

## 1. Purpose

Controls source, tests, and evidence for structured answer assembly, confidence, and inline trace.

## 2. Scope

### In Scope

* 15-field/3-category answer with source refs + missing marking, four states, confidence bands,
  inline expandable trace.

### Out of Scope

* Retrieval (t16), clarification (t15), feedback (t18).

## 3. Constraints

| Type | Constraint |
| ---- | ---------- |
| Evidence | Source-backed, honest gaps (BA-TRACE-001, NFR-REL-001). |
| Accessibility | Status not by color alone (NFR-USE-002). |

## 4. Inputs

| Artifact | Required use |
| -------- | ------------ |
| Objective | Full product baseline delivery boundary. |
| Upstream artifact | t15/t16/t09; SDS-CMP-008. |
| Interview record | not available |
| Impact report | not available |

## 5. Expected Output

| Output | Path | Trace IDs | Acceptance condition |
| ------ | ---- | --------- | -------------------- |
| Answer + trace | src/backend/search/answer/, frontend search answer | `FR-SEARCH-004` | Answer/state/confidence/trace tests pass. |
| Test code | src/backend/tests/test_answer_assembly.py | `FR-SEARCH-006` | Tests pass. |
| Evidence | docs/workflow/evidence/o00-t17-structured-answer-trace.md | — | Test run recorded. |

## 6. Traceability Rules

* Preserve `refs.objective` and `refs.artifact`.
* Record upstream in `refs.upstream` and `relations.depends_on`.
* Introduce no new requirements beyond confirmed specifications.

### 6.1 Expected Trace IDs

* `FR-SEARCH-004`, `FR-SEARCH-005`, `FR-SEARCH-006`, `FR-SEARCH-007`, `BA-TRACE-001`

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
