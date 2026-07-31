# Evidence: Conversation Contract

**ID:** o04-e01-conversation-contract
**Task Ref:** `.devflow/tasks/o04/t01-conversation-contract.md`
**Executed By:** Cursor
**Execution Date:** 2026-07-30
**Status:** partial
**UI Design Refs:** `.devflow/design/README.md` §5.3

---

## 1. Summary

Added shared conversation request/response contracts for clarifying, answer, lowConfidence, and no_results variants with fixed Trace tree taxonomy (3 sections / 13 fields), citations, confidence/similarity, stream events, and g05 field exclusion.

---

## 2. Files Changed

| File                                                            | Change Type | Description                   |
| --------------------------------------------------------------- | ----------- | ----------------------------- |
| `src/backend/app/schemas/conversation.py`                       | created     | Backend Pydantic contracts    |
| `src/frontend/src/types/conversation.ts`                        | created     | Frontend TypeScript contracts |
| `src/backend/tests/unit/test_conversation_contract.py`          | created     | Schema/discriminator tests    |
| `src/frontend/src/types/__tests__/conversationContract.test.ts` | created     | Frontend contract tests       |

---

## 4. Test Results

| Criterion                       | Result | Notes                            |
| ------------------------------- | ------ | -------------------------------- |
| Response discriminators         | PARTIAL | 3 `type` values; lowConfidence is a boolean flag |
| Fixed 13-field order            | PASS   | section + field validators       |
| g05 exclusion                   | PARTIAL | helper rejects keys; schema itself ignores extras |
| Frontend/backend enum alignment | PARTIAL | values currently match, but no cross-contract drift test |

## 5. QA Revalidation (2026-07-31)

Commands and results:

```text
python -m pytest tests/unit/test_conversation_contract.py -q
8 passed

npm.cmd test -- --run src/types/__tests__/conversationContract.test.ts
5 passed

npm.cmd run type-check
passed
```

The implemented values currently align and all targeted tests pass. The task remains
in progress because the acceptance criteria require four discriminator-verifiable
variants, contract-level g05 field rejection, and an automated frontend/backend drift
check. Those guarantees are not yet provided by the current tests and schemas.

---

## 6. Next Suggested Task

**Next task:** `o04/t02-problem-determination-clarification`
