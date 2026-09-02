---
meta:
  type: evidence
  id: "o00-t15-problem-input-clarification"
  title: "Problem input & clarification"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Claude Code"
  execution_date: "2026-09-02"
  execution_time: "2026-09-02 15:30-15:55 +08:00"
  created: "2026-09-02"
  updated: "2026-09-02"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o00/t15-problem-input-clarification.md"
  execution_boundary: "docs/workflow/boundaries/o00-t15-problem-input-clarification.md"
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

# Evidence: Problem input & clarification

---

## 1. Summary

Implemented and verified the `t15` consultation-orchestration boundary (stage `S07`). The backend
processes a stateless consultation request (question + frontend-provided conversation context +
clarification answers), decides clarification vs. readiness, assembles the query context, and blocks
search as a whole when the centralized LLM determination (`t10`) reports no valid configuration. The
service holds no repository, so it structurally cannot persist conversation transcripts. A frontend
Issue Trace Chat screen owns the conversation context and visible history and supports send / skip
clarification, aligned to `docs/design/issue_trace_chat.html`. Retrieval (`t16`) and answer assembly
(`t17`) are downstream.

---

## 2. Files Changed

| File | Change Type | Description |
| ---- | ----------- | ----------- |
| `src/backend/search/__init__.py` | created | Search module export. |
| `src/backend/search/models.py` | created | ConsultationStatus + ConsultationOutcome. |
| `src/backend/search/service.py` | created | Stateless clarification/readiness decision; honors `t10` blocking. |
| `src/backend/search/router.py` | created | `/api/search/consult`. |
| `src/backend/app/main.py` | modified | Wired ConsultationService + router. |
| `src/backend/pyproject.toml` | modified | Added `search*` to package discovery. |
| `src/backend/tests/test_consultation.py` | created | Clarify/skip/append/blocked tests. |
| `src/frontend/src/features/search/chat/IssueTraceChatScreen.tsx` | created | Chat screen with context + history + skip. |
| `src/frontend/src/features/search/chat/__tests__/chat.test.tsx` | created | Clarify/skip/blocked tests. |
| `src/frontend/src/app/AppShell.tsx` | modified | Mounted chat screen on the Search route; passes shell-owned conversation context. |

---

## 3. Behavior Added

* `POST /api/search/consult` returns `clarifying` (with questions) when the question is thin and no
  context/answers are provided, `ready_for_retrieval` when clarification is skipped or context is
  sufficient, and `blocked` (with reasons + admin contact) when no valid LLM configuration.
* Clarification answers and conversation context are appended into the assembled query context.
* The backend never persists transcripts: `ConsultationService` takes no repository, and the
  foundation repository already blocks conversation collections.
* The frontend shell owns conversation context (FR-SEARCH-008); the chat screen renders it plus the
  visible conversation history.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion | Result | Notes |
| --------- | ------ | ----- |
| Users submit questions; frontend keeps visible conversation history. | PASS | Chat screen renders history list; shell owns conversation context. |
| System raises clarification questions when context is insufficient; users can skip. | PASS | `test_thin_question_triggers_clarification`, `test_skip_clarification_proceeds_to_retrieval`. |
| Clarification answers append to query context; screen matches `issue_trace_chat.html`. | PASS | `test_clarification_answers_append_to_context_and_proceed`. |
| Backend processes each request from supplied context without persisting transcripts. | PASS | Service holds no repository; foundation blocks conversation collections. |
| With no valid LLM config, search is blocked with reason. | PASS | `test_search_is_blocked_without_valid_llm_configuration`. |

### Test Output

```text
cd src/backend && pytest tests/test_consultation.py
4 passed

cd src/backend && pytest
46 passed

cd src/frontend && npm test -- --run features/search/chat
3 passed

cd src/frontend && npm run build
built
```

### UI Design Verification

| Design Reference | State / Check | Result | Notes |
| ---------------- | ------------- | ------ | ----- |
| `docs/design/issue_trace_chat.html` | Question input + conversation history | PASS | Chat screen renders history and question/context inputs. |
| `docs/design/issue_trace_chat.html` | Clarification + skip + blocked states | PASS | Clarification list, skip button, and blocked alert render. |

---

## 5. Known Limitations

* Retrieval (`t16`) and structured answer/confidence/trace (`t17`) are downstream; `ready_for_retrieval`
  is the handoff point.
* The clarification decision uses a deterministic heuristic; richer RAG-field-driven clarification is
  refined when the AI adapter is exercised in retrieval/answer tasks.

---

## 6. Next Suggested Task

**Next task:** stage `S08` (`t13` upload processing & indexing pipeline) from
`docs/workflow/tasks/o00/plan.md`.
