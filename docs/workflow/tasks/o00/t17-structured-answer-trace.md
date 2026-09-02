---
meta:
  type: task
  id: "o00-t17-structured-answer-trace"
  title: "Structured answer, confidence & trace"
  track: "requirement"
  status: "completed"
  complexity: "L"
  estimated_duration: "4 days"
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
  execution_boundary: "docs/workflow/boundaries/o00-t17-structured-answer-trace.md"
  evidence: "docs/workflow/evidence/o00-t17-structured-answer-trace.md"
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
---

# Task: Structured answer, confidence & trace

> Implementation Task. Its Execution Task Boundary is separate from all specification Boundaries.

---

## 1. Purpose

After this task, the system produces a structured Problem Trace answer over the 15 RAG fields in
three categories with source references and honest gap marking, displays four answer states plus
confidence (0-100 with high/medium/low bands), and renders inline expandable trace blocks
(SDS-CMP-008, FR-SEARCH-004/005/006/007).

---

## 2. Boundary

### In Scope

* Structured answer: 15 fields, 3 categories, source refs, missing-field marking (FR-SEARCH-004).
* Answer states: clarifying/answering/lowConfidence/no_results (FR-SEARCH-005).
* Confidence 0-100 from avg similarity + result count; bands >0.8/0.6-0.8/<0.6 with low warning;
  text + non-color indicators (FR-SEARCH-006).
* Inline trace: expand/collapse, full show/hide; field name/value/source/confidence/similarity
  (FR-SEARCH-007); per `issue_trace_chat.html`.

### Out of Scope

* Retrieval (t16), clarification (t15); feedback rating (t18) consumes the produced answer.

---

## 3. Must / Must Not

### Must

* Keep answer claims evidence-backed with source refs; mark missing honestly (BA-TRACE-001, NFR-REL-001).
* Convey status by text/icon, not color alone (NFR-USE-002).

### Must Not

* Fill missing fields with unsupported content.

## 4. Inputs

| Artifact | Source |
| -------- | ------ |
| Answer assembly component | docs/specs/sds.md (SDS-CMP-008) |
| Search requirements | docs/specs/srs.md (FR-SEARCH-004/005/006/007) |
| Chat/trace screen | docs/design/issue_trace_chat.html |

## 5. Outputs

| Artifact | Path |
| -------- | ---- |
| Answer assembly backend | src/backend/search/answer/ |
| Answer + trace UI | src/frontend/src/features/search/answer/ |
| Test code | src/backend/tests/test_answer_assembly.py |
| Execution Task Boundary | docs/workflow/boundaries/o00-t17-structured-answer-trace.md |
| Evidence | docs/workflow/evidence/o00-t17-structured-answer-trace.md |

## 6. Acceptance Criteria

* [x] Answer includes all 15 fields in 3 categories; populated fields carry source refs; missing marked.
* [x] Four answer states render with clear feedback.
* [x] Confidence shows percentage + bands; <0.6 warns; chunks show similarity; non-color indicators.
* [x] Inline trace expands/collapses and toggles full visibility; matches `issue_trace_chat.html`.

## 7. Test Plan

```
cd src/backend && pytest tests/test_answer_assembly.py
cd src/frontend && npm test -- features/search/answer
```

## 8. Notes

Consumes t16 retrieval + t09 AI adapter; hands answer/context/evidence to t18 feedback.
