# Evidence: Structured Issue API

**ID:** o05-e04-structured-issue-api
**Task Ref:** `.devflow/tasks/o05/t04-structured-issue-api.md`
**Status:** completed
**Last Reviewed:** 2026-08-01

## Summary

Added issue preview/create endpoints that prefill 13 Trace fields from supported answers, assign stable `ISS-#####` IDs, enforce owner isolation and idempotency, and keep source/evidence server-owned.

## Test Results

| Criterion                     | Result |
| ----------------------------- | ------ |
| Preview metadata + 13 fields  | PASS   |
| Create + idempotency          | PASS   |
| Owner isolation / eligibility | PASS   |

## 2026-08-01 Acceptance Review

| Acceptance item                                                                               | Status | Evidence                                                                                                                                                                                                     |
| --------------------------------------------------------------------------------------------- | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Preview includes metadata, fixed 13 fields, source, query/answer, and evidence links          | PASS   | `test_issue_preview_contains_trace_fields` passed and asserts `TRACE_FIELD_KEYS` length 13, source, evidence, query, and answer id.                                                                          |
| Create returns stable ID and duplicate retry does not create duplicate issue                  | PASS   | `test_issue_create_idempotent_and_rejects_invalid` passed and asserts `ISS-` ID plus same ID on retry.                                                                                                       |
| Tampered references, non-owner access, invalid metadata/fields are safely rejected or ignored | PASS   | API tests cover invalid type, unsupported answer, and owner isolation; service/schema inspection confirms client cannot submit source/evidence references and server rebuilds them from the answer snapshot. |

## Commands Re-run

```text
python -m pytest tests/integration/test_issue_api.py tests/unit/test_feedback_persistence.py -q
# 5 passed
```

## Next

`o05/t05-feedback-ui-foundation`
