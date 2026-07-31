# Evidence: Issue Trace Conversation Validation

**ID:** o04-e01-issue-trace-conversation
**Task Ref:** `.devflow/tasks/o04/t10-conversation-validation.md`
**Executed By:** Cursor
**Execution Date:** 2026-07-30
**Status:** partial
**UI Design Refs:** `.devflow/design/README.md` §5.3, `.devflow/design/Issue Trace Search.html`

---

## 1. Summary

2026-07-31 QA 複驗確認 O04 尚未完成。Backend/frontend 自動化測試大致通過，
但 t01-t09 均有未達驗收項目；frontend lint、E2E、browser/visual/accessibility
與 English API docs gates 亦未通過。

---

## 2. Success Criteria Mapping

| Objective criterion                                    | Result | Evidence                                   |
| ------------------------------------------------------ | ------ | ------------------------------------------ |
| Submit question with request/error/cancel/retry states | FAIL    | 未接 SSE；cancel 不 abort；測試不完整       |
| Clarification before retrieval when incomplete         | PARTIAL | assistant 問句會污染 slot 判定              |
| Frontend session context, no backend history           | PARTIAL | context 有；persistence 證據強度不足        |
| Fixed 3 sections / 13 fields with empty placeholders   | PARTIAL | 基本結構有；DOM/multiple-entry coverage 不足 |
| Source, citation, confidence, similarity               | FAIL    | UI 未顯示 locator/excerpt；binding 有反例   |
| lowConfidence warning + collapsed default              | PASS    | assembler flag + UI/session tests          |
| no_results with Upload/Rephrase                        | PARTIAL | 基本 actions 有；navigation/a11y/E2E 未驗證 |
| Non-owner evidence excluded                            | PASS    | retrieval + conversation flow tests        |
| No rating / assessment / New Issue                     | PARTIAL | production surface 無；audit matrix 不完整  |
| Deterministic quality gates                            | FAIL    | lint/E2E/browser/visual/a11y/docs 未通過    |

---

## 3. Commands

```bash
cd src/backend
pytest tests/integration/test_conversation_flow.py tests/unit/test_conversation_contract.py tests/unit/test_problem_determination.py tests/unit/test_evidence_retrieval.py tests/unit/test_trace_answer_assembler.py tests/integration/test_chat_api.py
python scripts/validate_conversation_local.py

cd src/frontend
npm test -- chat-foundation clarifying-no-results trace-answer conversationContract
npm run build
```

---

## 4. Documentation

- `docs/issue-trace-conversation-api.md`：不存在，待建立。

---

## 5. Known Limitations

- Retrieval uses deterministic in-memory keyword overlap (ChromaDB adapter deferred)
- Problem determination uses heuristic slot detection (no paid LLM provider in tests)
- Chrome/Edge、visual、responsive、keyboard、contrast 與 WCAG 2.1 AA 尚未執行
- t01-t09 詳細缺口已記錄於各 task/evidence
