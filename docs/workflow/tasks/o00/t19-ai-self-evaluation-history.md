---
meta:
  type: task
  id: "o00-t19-ai-self-evaluation-history"
  title: "AI self-evaluation & chat history"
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
  execution_boundary: "docs/workflow/boundaries/o00-t19-ai-self-evaluation-history.md"
  evidence: "docs/workflow/evidence/o00-t19-ai-self-evaluation-history.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/chat_history.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t18-answer-rating.md"
    - "docs/workflow/tasks/o00/t09-llm-provider-model-configuration.md"
  supersedes: []
  superseded_by: null
---

# Task: AI self-evaluation & chat history

> Implementation Task. Its Execution Task Boundary is separate from all specification Boundaries.

---

## 1. Purpose

After this task, submitting feedback triggers an AI self-evaluation scoring relevance, accuracy,
completeness, traceability, actionability (0-10 each), persists the full feedback record, and Chat
History shows 10-point averages, rated counts, low scores, New Issues created, and dimension trends
(SDS-CMP-009, SDS-FLOW-004, FR-FEEDBACK-004/005).

---

## 2. Boundary

### In Scope

* AI self-evaluation on submit; 5 dimensions 0-10; stored with the feedback record.
* Feedback record persistence: rating, tags, comment, self-eval, timestamp, answer/query context.
* Chat History: 10-point average, rated count, low-scoring, New Issues created, dimension trends;
  per `chat_history.html`.

### Out of Scope

* Rating input (t18) and New Issue creation/Feedback History (t20).

---

## 3. Must / Must Not

### Must

* Use t09 AI adapter for self-evaluation; honor t10 blocking.
* Persist feedback/answer context as the explicit stateless-backend exception (CAS-CON-004).

### Must Not

* Present dimension trends by color alone (NFR-USE-002).

## 4. Inputs

| Artifact | Source |
| -------- | ------ |
| Feedback component / flow | docs/specs/sds.md (SDS-CMP-009, SDS-FLOW-004) |
| Feedback requirements | docs/specs/srs.md (FR-FEEDBACK-004/005) |
| Chat history screen | docs/design/chat_history.html |

## 5. Outputs

| Artifact | Path |
| -------- | ---- |
| Self-eval + history backend | src/backend/feedback/evaluation/, src/backend/feedback/history/ |
| Chat History UI | src/frontend/src/features/feedback/history/ |
| Test code | src/backend/tests/test_self_eval_history.py |
| Execution Task Boundary | docs/workflow/boundaries/o00-t19-ai-self-evaluation-history.md |
| Evidence | docs/workflow/evidence/o00-t19-ai-self-evaluation-history.md |

## 6. Acceptance Criteria

* [x] Feedback submission triggers AI self-evaluation across the 5 dimensions (0-10 each).
* [x] Feedback records persist with rating/tags/comment/self-eval/timestamp/context.
* [x] Chat History shows 10-point average, rated count, low scores, New Issues created, trends.
* [x] Screen matches `chat_history.html`.

## 7. Test Plan

```
cd src/backend && pytest tests/test_self_eval_history.py
cd src/frontend && npm test -- features/feedback/history
```

## 8. Notes

Consumes t18 feedback input; New Issue records (t20) surface in these summaries.
