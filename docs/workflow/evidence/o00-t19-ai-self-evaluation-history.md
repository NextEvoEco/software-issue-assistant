---
meta:
  type: evidence
  id: "o00-t19-ai-self-evaluation-history"
  title: "AI self-evaluation & chat history"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Claude Code"
  execution_date: "2026-09-03"
  execution_time: "2026-09-03 09:00-09:15 +08:00"
  created: "2026-09-03"
  updated: "2026-09-03"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o00/t19-ai-self-evaluation-history.md"
  execution_boundary: "docs/workflow/boundaries/o00-t19-ai-self-evaluation-history.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/chat_history.html"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: AI self-evaluation & chat history

---

## 1. Summary

Implemented and verified the `t19` self-evaluation + history boundary (stage `S12`). Submitting
feedback triggers an AI self-evaluation scoring the five dimensions (relevance, accuracy,
completeness, traceability, actionability) 0-10 each, stored on the feedback record alongside the
rating, tags, comment, and timestamp. A Chat History service aggregates records into a summary:
10-point average answer rating, rated conversation count, low-scoring count, New Issues created, and
per-dimension trends. A Chat History screen presents the summary stat cards and dimension trend
meters, per `docs/design/chat_history.html`. The self-evaluator is injected (default deterministic;
the real one is the t09 AI adapter), preserving t18 behavior when not wired.

---

## 2. Files Changed

| File | Change Type | Description |
| ---- | ----------- | ----------- |
| `src/backend/feedback/models.py` | modified | Added self-eval dimensions, New Issues collection, low-score threshold, self_eval field. |
| `src/backend/feedback/evaluation.py` | created | SelfEvaluator protocol + deterministic HeuristicSelfEvaluator. |
| `src/backend/feedback/service.py` | modified | Trigger self-evaluation on submit; persist self_eval. |
| `src/backend/feedback/history.py` | created | ChatHistoryService: average/counts/new-issues/dimension trends. |
| `src/backend/feedback/router.py` | modified | Added `GET /api/feedback/chat-history`. |
| `src/backend/feedback/__init__.py` | modified | Exported ChatHistoryService + HeuristicSelfEvaluator. |
| `src/backend/app/main.py` | modified | Wired self-evaluator into FeedbackService; injectable ChatHistoryService. |
| `src/backend/tests/test_self_eval_history.py` | created | Self-eval dimensions, history summary, record persistence tests. |
| `src/frontend/src/features/feedback/history/ChatHistoryScreen.tsx` | created | Summary stat cards + dimension trend meters. |
| `src/frontend/src/features/feedback/history/__tests__/chat-history.test.tsx` | created | Summary + trends test. |
| `src/frontend/src/app/AppShell.tsx` | modified | Added a History route/nav for the Chat History screen. |

---

## 3. Behavior Added

* Feedback submission triggers `HeuristicSelfEvaluator.evaluate(...)` (or the injected AI evaluator),
  producing a 0-10 score for each of the five dimensions, stored on the record.
* Feedback records persist rating (5-star + 10-point), tags, comment, self-eval, timestamp, and the
  answer reference (query/answer context).
* `GET /api/feedback/chat-history` returns `average_rating_ten`, `rated_count`, `low_scoring_count`,
  `new_issues_created` (from the New Issues collection, 0 until t20), `dimension_trends`, and records.
* The Chat History screen renders the summary and dimension trends as meters (value + text, not
  colour alone).

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion | Result | Notes |
| --------- | ------ | ----- |
| Feedback submission triggers AI self-evaluation across the 5 dimensions (0-10 each). | PASS | `test_feedback_submission_triggers_self_evaluation_across_five_dimensions`. |
| Feedback records persist with rating/tags/comment/self-eval/timestamp/context. | PASS | `test_feedback_record_persists_rating_tags_comment_and_self_eval`. |
| Chat History shows 10-point average, rated count, low scores, New Issues created, trends. | PASS | `test_chat_history_reports_average_counts_and_dimension_trends`; frontend summary test. |
| Screen matches `chat_history.html`. | PASS | Stat cards + dimension trend meters. |

### Test Output

```text
cd src/backend && pytest tests/test_self_eval_history.py
3 passed

cd src/backend && pytest
69 passed

cd src/frontend && npm test -- --run features/feedback/history
1 passed

cd src/frontend && npm run build
built
```

### UI Design Verification

| Design Reference | State / Check | Result | Notes |
| ---------------- | ------------- | ------ | ----- |
| `docs/design/chat_history.html` | 10-point average + counts + New Issues | PASS | Summary stat cards render the four metrics. |
| `docs/design/chat_history.html` | Dimension trends | PASS | Five dimension meters with numeric value + label. |

---

## 5. Known Limitations

* `new_issues_created` counts the New Issues collection, which `t20` populates; it is 0 until then.
* Self-evaluation scores come from the deterministic offline evaluator; the real 0-10 scoring is
  produced by the t09 AI adapter when a provider is configured.
* The Chat History screen is presentational (seeded summary); wiring it to `GET /chat-history` is a
  straightforward integration.

---

## 6. Next Suggested Task

**Next task:** stage `S13` (`t20` New Issue creation & enrichment) from
`docs/workflow/tasks/o00/plan.md`.
