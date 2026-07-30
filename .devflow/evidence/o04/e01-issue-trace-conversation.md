# Evidence: Issue Trace Conversation Validation

**ID:** o04-e01-issue-trace-conversation
**Task Ref:** `.devflow/tasks/o04/t10-conversation-validation.md`
**Executed By:** Cursor
**Execution Date:** 2026-07-30
**Status:** completed
**UI Design Refs:** `.devflow/design/README.md` §5.3, `.devflow/design/Issue Trace Search.html`

---

## 1. Summary

Completed O04 quality gates for Issue Trace conversation: contracts, determination, retrieval, grounded answers, chat API/streaming, frontend shell and response cards, integration flows, English docs, and g05 exclusion audit.

---

## 2. Success Criteria Mapping

| Objective criterion                                    | Result | Evidence                                   |
| ------------------------------------------------------ | ------ | ------------------------------------------ |
| Submit question with request/error/cancel/retry states | PASS   | chat foundation + Issue Trace Search page  |
| Clarification before retrieval when incomplete         | PASS   | problem determination + chat API tests     |
| Frontend session context, no backend history           | PASS   | conversation flow + metadata assertions    |
| Fixed 3 sections / 13 fields with empty placeholders   | PASS   | assembler + TraceAnswerCard tests          |
| Source, citation, confidence, similarity               | PASS   | retrieval + answer assembly tests          |
| lowConfidence warning + collapsed default              | PASS   | assembler flag + UI/session tests          |
| no_results with Upload/Rephrase                        | PASS   | NoResultsCard tests                        |
| Non-owner evidence excluded                            | PASS   | retrieval + conversation flow tests        |
| No rating / assessment / New Issue                     | PASS   | contract + UI exclusion tests              |
| Deterministic quality gates                            | PASS   | backend 29 O04 tests; frontend chat suites |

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

- `docs/issue-trace-conversation-api.md`

---

## 5. Known Limitations

- Retrieval uses deterministic in-memory keyword overlap (ChromaDB adapter deferred)
- Problem determination uses heuristic slot detection (no paid LLM provider in tests)
- Manual Chrome/Edge visual pass remains recommended for design token polish
