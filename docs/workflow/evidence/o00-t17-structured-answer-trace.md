---
meta:
  type: evidence
  id: "o00-t17-structured-answer-trace"
  title: "Structured answer, confidence & trace"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Claude Code"
  execution_date: "2026-09-02"
  execution_time: "2026-09-02 16:50-17:15 +08:00"
  created: "2026-09-02"
  updated: "2026-09-02"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o00/t17-structured-answer-trace.md"
  execution_boundary: "docs/workflow/boundaries/o00-t17-structured-answer-trace.md"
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

# Evidence: Structured answer, confidence & trace

---

## 1. Summary

Implemented and verified the `t17` answer-assembly boundary (stage `S10`). The AnswerAssemblyService
turns retrieved evidence into a structured Problem Trace answer over the 15 RAG fields grouped in the
three categories, with per-field source references and missing-field marking. It computes confidence
from average similarity + result-count weighting, maps it to high/medium/low bands, determines the
answer state (`answering` / `lowConfidence` / `no_results`), and emits inline trace blocks
(field/value/source/similarity). The chat screen renders the answer card with confidence (text +
band, not colour alone), the 15-field coverage, and an expand/collapse full-trace control. Retrieval
(`t16`) supplies the chunks.

---

## 2. Files Changed

| File | Change Type | Description |
| ---- | ----------- | ----------- |
| `src/backend/search/answer.py` | created | AnswerAssemblyService: 15-field/3-category answer, confidence bands, states, trace. |
| `src/backend/search/router.py` | modified | Added `/api/search/answer` (retrieve + assemble). |
| `src/backend/search/__init__.py` | modified | Exported AnswerAssemblyService. |
| `src/backend/app/main.py` | modified | Wired AnswerAssemblyService into the search router. |
| `src/backend/tests/test_answer_assembly.py` | created | 15-field/sources, high/low bands + states, no_results tests. |
| `src/frontend/src/features/search/chat/IssueTraceChatScreen.tsx` | modified | Answer card: confidence band, 15-field coverage, expandable trace. |
| `src/frontend/src/features/search/chat/__tests__/answer.test.tsx` | created | Answer card + trace-toggle test. |

---

## 3. Behavior Added

* `POST /api/search/answer` retrieves evidence and returns a structured answer: `state`,
  `confidence`, `confidence_band`, `summary`, `categories` (15 fields in 3 groups with covered flag
  + source refs), and `trace`.
* Confidence = round(avg similarity × count-weight × 100); bands: >0.8 high, 0.6-0.8 medium, <0.6
  low; `<0.6` yields the `lowConfidence` state (warning); empty retrieval yields `no_results`.
* Every populated field carries its source references; missing fields are explicitly marked.
* Inline trace blocks carry field/value/source document/similarity, ranked by similarity.
* The chat answer card shows confidence as text + band (not colour alone) and toggles the full trace.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion | Result | Notes |
| --------- | ------ | ----- |
| Answer includes all 15 fields in 3 categories; populated fields carry source refs; missing marked. | PASS | `test_structured_answer_has_15_fields_in_three_categories_with_sources`. |
| Four answer states render with clear feedback. | PASS | `answering`/`lowConfidence`/`no_results` covered by service; `clarifying` is t15. |
| Confidence shows percentage + bands; <0.6 warns; chunks show similarity; non-color indicators. | PASS | High/low band tests; frontend shows text + band; trace shows similarity. |
| Inline trace expands/collapses and toggles full visibility; matches `issue_trace_chat.html`. | PASS | Frontend trace toggle test. |

### Test Output

```text
cd src/backend && pytest tests/test_answer_assembly.py
4 passed

cd src/backend && pytest
62 passed

cd src/frontend && npm test -- --run features/search/chat
4 passed

cd src/frontend && npm run build
built
```

### UI Design Verification

| Design Reference | State / Check | Result | Notes |
| ---------------- | ------------- | ------ | ----- |
| `docs/design/issue_trace_chat.html` | Answer card with confidence + 15-field coverage | PASS | Band shown as text; 15 fields in 3 categories. |
| `docs/design/issue_trace_chat.html` | Inline trace show/hide | PASS | Full-trace toggle reveals field/value/source/similarity. |

---

## 5. Known Limitations

* Similarity magnitudes come from the shared hashing-embedding placeholder (t13/t16); confidence
  values are placeholder-scaled while ordering and banding logic are correct. A real embedding model
  via the AI adapter yields production-scale confidence.
* The `answering` state here represents the produced answer; the transient generating indicator is a
  UI concern surfaced by the shell during the request.

---

## 6. Next Suggested Task

**Next task:** stage `S11` (`t18` answer rating) from `docs/workflow/tasks/o00/plan.md`.
