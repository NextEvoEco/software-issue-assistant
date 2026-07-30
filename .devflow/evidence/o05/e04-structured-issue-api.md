# Evidence: Structured Issue API

**ID:** o05-e04-structured-issue-api
**Task Ref:** `.devflow/tasks/o05/t04-structured-issue-api.md`
**Status:** completed

## Summary

Added issue preview/create endpoints that prefill 13 Trace fields from supported answers, assign stable `ISS-#####` IDs, enforce owner isolation and idempotency, and keep source/evidence server-owned.

## Test Results

| Criterion                     | Result |
| ----------------------------- | ------ |
| Preview metadata + 13 fields  | PASS   |
| Create + idempotency          | PASS   |
| Owner isolation / eligibility | PASS   |

## Next

`o05/t05-feedback-ui-foundation`
