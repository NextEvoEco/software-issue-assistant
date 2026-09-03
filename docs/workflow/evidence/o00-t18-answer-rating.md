---
meta:
  type: evidence
  id: "o00-t18-answer-rating"
  title: "Answer rating, tags & comments"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Claude Code"
  execution_date: "2026-09-03"
  execution_time: "2026-09-03 08:30-08:50 +08:00"
  created: "2026-09-03"
  updated: "2026-09-03"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o00/t18-answer-rating.md"
  execution_boundary: "docs/workflow/boundaries/o00-t18-answer-rating.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/issue_trace_chat.html"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: Answer rating, tags & comments

---

## 1. Summary

Implemented and verified the `t18` feedback-input boundary (stage `S11`). Users rate a Problem Trace
answer with a 5-star half-star control that is converted to a 10-point internal scale, select
multiple predefined quick tags, and add an optional comment. Submission requires a rating (the
control is gated). The feedback record is persisted for `t19` (AI self-evaluation, history) and
`t20` (New Issue) to build on. The chat answer card now renders the feedback panel with a disabled
Submit until a rating is chosen.

---

## 2. Files Changed

| File | Change Type | Description |
| ---- | ----------- | ----------- |
| `src/backend/feedback/__init__.py` | created | Feedback module export. |
| `src/backend/feedback/models.py` | created | Quick tags, feedback collection, FeedbackRecord. |
| `src/backend/feedback/service.py` | created | Rating validation + 10-point conversion, tag/comment capture, persistence. |
| `src/backend/feedback/router.py` | created | `POST /api/feedback`. |
| `src/backend/app/main.py` | modified | Wired FeedbackService + router. |
| `src/backend/pyproject.toml` | modified | Added `feedback*` to package discovery. |
| `src/backend/tests/test_feedback_rating.py` | created | Conversion, rating-required, invalid rating/tags, optional comment. |
| `src/frontend/src/features/feedback/panel/FeedbackPanel.tsx` | created | 5-star half-star rating, quick tags, comment, gated Submit. |
| `src/frontend/src/features/feedback/panel/__tests__/feedback.test.tsx` | created | Gating + conversion, tags + comment tests. |
| `src/frontend/src/features/search/chat/IssueTraceChatScreen.tsx` | modified | Rendered the feedback panel in the answer card. |

---

## 3. Behavior Added

* `POST /api/feedback` accepts `answer_ref`, `rating_stars`, `tags`, `comment`; converts the star
  rating (0.5-5 in half steps) to a 10-point scale (`rating_ten = stars * 2`) and persists a
  feedback record.
* Submission without a rating is rejected (`422`, "A rating is required..."); invalid ratings and
  unknown tags are rejected.
* Comment is optional; tags are validated against the predefined quick-tag set and de-duplicated.
* The frontend feedback panel disables Submit until a rating is selected and shows the 10-point
  conversion; multiple tags and an optional comment are supported.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion | Result | Notes |
| --------- | ------ | ----- |
| Users select a 5-star half-star rating converted to a 10-point scale. | PASS | `test_rating_converts_five_star_half_to_ten_point_with_tags_and_comment` (4.5 → 9.0). |
| Submit is disabled until a rating is chosen. | PASS | Backend rejects missing rating; frontend disables Submit until a star is chosen. |
| Users select multiple quick tags and an optional comment, saved with the feedback. | PASS | Tags list + optional comment persisted; frontend multi-tag + comment test. |

### Test Output

```text
cd src/backend && pytest tests/test_feedback_rating.py
4 passed

cd src/backend && pytest
66 passed

cd src/frontend && npm test -- --run features/feedback/panel
2 passed

cd src/frontend && npm run build
built
```

### UI Design Verification

| Design Reference | State / Check | Result | Notes |
| ---------------- | ------------- | ------ | ----- |
| `docs/design/issue_trace_chat.html` | Feedback panel with gated Submit | PASS | Submit disabled until a star is selected; 10-point conversion shown. |
| `docs/design/issue_trace_chat.html` | Quick tags + optional comment | PASS | Multiple tags selectable; comment optional. |

---

## 5. Known Limitations

* AI self-evaluation on submit, feedback records list, and Chat History summaries are `t19`; New
  Issue creation is `t20`. `t18` captures and persists the base feedback input only.
* The frontend panel is presentational (local state); wiring the panel to `POST /api/feedback` is a
  straightforward integration handled with the history/analytics work in `t19`.

---

## 6. Next Suggested Task

**Next task:** stage `S12` (`t19` AI self-evaluation & chat history) from
`docs/workflow/tasks/o00/plan.md`.
