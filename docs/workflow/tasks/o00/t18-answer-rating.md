---
meta:
  type: task
  id: "o00-t18-answer-rating"
  title: "Answer rating, tags & comments"
  track: "requirement"
  status: "completed"
  complexity: "S"
  estimated_duration: "1-2 days"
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
  execution_boundary: "docs/workflow/boundaries/o00-t18-answer-rating.md"
  evidence: "docs/workflow/evidence/o00-t18-answer-rating.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/issue_trace_chat.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t17-structured-answer-trace.md"
  supersedes: []
  superseded_by: null
---

# Task: Answer rating, tags & comments

> Implementation Task. Its Execution Task Boundary is separate from all specification Boundaries.

---

## 1. Purpose

After this task, users rate a Problem Trace answer with a 5-star half-star control (converted to a
10-point internal scale), pick quick tags, and add an optional comment, with Submit disabled until
a rating is chosen (SDS-CMP-009 rating, FR-FEEDBACK-001/002/003).

---

## 2. Boundary

### In Scope

* Feedback panel with 5-star half-star rating → 10-point conversion; Submit gated on rating.
* Multiple quick tags; optional free-text comment captured with the feedback.

### Out of Scope

* AI self-evaluation + history (t19) and New Issue (t20) — this task captures the base feedback input.

---

## 3. Must / Must Not

### Must

* Convert 5-star half-star to 10-point scale (FR-FEEDBACK-001).
* Keep Submit disabled until rating is selected.

### Must Not

* Persist the record shape here in a way that conflicts with t19's record model.

## 4. Inputs

| Artifact | Source |
| -------- | ------ |
| Feedback component | docs/specs/sds.md (SDS-CMP-009) |
| Feedback requirements | docs/specs/srs.md (FR-FEEDBACK-001/002/003) |
| Answer surface | docs/design/issue_trace_chat.html |

## 5. Outputs

| Artifact | Path |
| -------- | ---- |
| Feedback input backend | src/backend/feedback/rating/ |
| Feedback panel UI | src/frontend/src/features/feedback/panel/ |
| Test code | src/backend/tests/test_feedback_rating.py |
| Execution Task Boundary | docs/workflow/boundaries/o00-t18-answer-rating.md |
| Evidence | docs/workflow/evidence/o00-t18-answer-rating.md |

## 6. Acceptance Criteria

* [x] Users select a 5-star half-star rating converted to a 10-point scale.
* [x] Submit is disabled until a rating is chosen.
* [x] Users select multiple quick tags and an optional comment, saved with the feedback.

## 7. Test Plan

```
cd src/backend && pytest tests/test_feedback_rating.py
cd src/frontend && npm test -- features/feedback/panel
```

## 8. Notes

Triggers t19 self-evaluation on submit; shares the answer/context from t17.
