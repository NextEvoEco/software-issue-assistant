---
meta:
  type: task
  id: "o00-t15-problem-input-clarification"
  title: "Problem input & clarification"
  track: "requirement"
  status: "completed"
  complexity: "M"
  estimated_duration: "3 days"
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
  execution_boundary: "docs/workflow/boundaries/o00-t15-problem-input-clarification.md"
  evidence: "docs/workflow/evidence/o00-t15-problem-input-clarification.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/issue_trace_chat.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t03-frontend-app-shell.md"
    - "docs/workflow/tasks/o00/t05-authorization-protected-routes.md"
    - "docs/workflow/tasks/o00/t09-llm-provider-model-configuration.md"
    - "docs/workflow/tasks/o00/t10-llm-test-connection-blocking.md"
  supersedes: []
  superseded_by: null
---

# Task: Problem input & clarification

> Implementation Task. Its Execution Task Boundary is separate from all specification Boundaries.

---

## 1. Purpose

After this task, users pose a support question on the Problem Trace Search page and engage in
multi-turn clarification (unbounded rounds, skippable), with the frontend owning conversation
context and the backend handling each request statelessly (SDS-CMP-007, FR-SEARCH-001/002/008).

---

## 2. Boundary

### In Scope

* Problem Trace Search chat: question input, visible conversation history (frontend-owned).
* Clarification-question generation when context is insufficient; free text/quick options.
* Skip-clarification path into retrieval; append clarification answers to query context.
* Stateless backend handling — each request carries sufficient context; screen per `issue_trace_chat.html`.

### Out of Scope

* Retrieval/matching (t16) and answer assembly/confidence/trace (t17) — this task orchestrates them.

---

## 3. Must / Must Not

### Must

* Keep backend stateless; frontend maintains conversation context (FR-SEARCH-008, CAS-CON-004).
* Honor t10 blocking when no valid LLM config.

### Must Not

* Persist conversation transcripts on the backend.

## 4. Inputs

| Artifact | Source |
| -------- | ------ |
| Consultation component | docs/specs/sds.md (SDS-CMP-007) |
| Search requirements | docs/specs/srs.md (FR-SEARCH-001/002/008) |
| Chat screen | docs/design/issue_trace_chat.html |

## 5. Outputs

| Artifact | Path |
| -------- | ---- |
| Consultation orchestration backend | src/backend/search/consultation/ |
| Chat UI | src/frontend/src/features/search/chat/ |
| Test code | src/backend/tests/test_consultation.py |
| Execution Task Boundary | docs/workflow/boundaries/o00-t15-problem-input-clarification.md |
| Evidence | docs/workflow/evidence/o00-t15-problem-input-clarification.md |

## 6. Acceptance Criteria

* [x] Users submit questions; frontend keeps visible conversation history.
* [x] System raises clarification questions when context is insufficient; users can skip.
* [x] Clarification answers append to query context; screen matches `issue_trace_chat.html`.
* [x] Backend processes each request from supplied context without persisting transcripts.
* [x] With no valid LLM config, search is blocked with reason.

## 7. Test Plan

```
cd src/backend && pytest tests/test_consultation.py
cd src/frontend && npm test -- features/search/chat
```

## 8. Notes

Calls t16 retrieval and t17 answer assembly; uses t09 AI adapter, honors t10 blocking.
