# Evidence: Knowledge Feedback (Objective O05)

**ID:** o05-e01-knowledge-feedback
**Objective Ref:** `.devflow/objective/o05-knowledge-feedback.md`
**Task Ref:** `.devflow/tasks/o05/t09-knowledge-feedback-validation.md`
**Status:** needs-follow-up
**Date:** 2026-07-30
**Last Reviewed:** 2026-08-01

## Summary

O05 delivers auditable knowledge feedback on supported Issue Trace answers:
1–10 rating with design tags/comment, async AI self-assessment, and structured
issue creation (`ISS-#####`). Signals are stored for analysis only and do not
alter retrieval, ranking, segments, or original answers.

## Objective Success Criteria

| Criterion                                                           | Result | Evidence                                                                                                 |
| ------------------------------------------------------------------- | ------ | -------------------------------------------------------------------------------------------------------- |
| Rating panel only on supported answers; rating required to submit   | PASS   | `trace-answer.test.tsx`, `rating-assessment.test.tsx`                                                    |
| 1–10, six tags, 500-char comment + validation states                | PASS   | `feedback-foundation.test.ts`, `test_feedback_api.py`                                                    |
| Duplicate/retry does not create multiple feedback rows              | PASS   | `test_feedback_api.py`, E2E                                                                              |
| Assessment after feedback commit; failure keeps feedback            | PASS   | `test_assessment_worker.py`, E2E                                                                         |
| Overall + five dimensions + notes persisted/displayed               | PASS   | worker tests, RatingPanel assessment UI                                                                  |
| Traceability to owner/query/answer/evidence/timestamps              | PASS   | domain models + issue preview/create                                                                     |
| New Issue prefills metadata/13 fields/source/evidence               | PASS   | `test_issue_api.py`, NewIssue tests                                                                      |
| Issue idempotency, stable ID, toast, answer reference               | PASS   | issue API + NewIssue toast                                                                               |
| Cross-user isolation                                                | PASS   | feedback/issue/E2E owner isolation                                                                       |
| Feedback does not change retrieval                                  | PASS   | E2E tree snapshot regression                                                                             |
| light/dark, responsive, keyboard, focus, contrast (component-level) | PARTIAL | CSS tokens + focus trap/Esc tests; headed Chrome/Edge and automated contrast sweep were not run            |
| Deterministic quality gates                                         | PARTIAL | backend pytest and frontend vitest/build pass; backend ruff blocked, backend mypy fails, frontend lint blocked |

## Commands

```text
cd src/backend
python -m pytest -q
# 114 passed

python -m ruff check .
# BLOCKED: No module named ruff

python -m mypy app
# FAIL: 12 errors in 9 files

cd src/frontend
npm.cmd test
# 14 files / 36 tests passed, with React act(...) and React Router future flag warnings

npm.cmd run build
# completed

npm.cmd run lint
# BLOCKED: ESLint configuration file not found
```

## Documentation

- `docs/tech/03-api-reference.md`
- `docs/tech/01-architecture.md`
- `docs/guide/04-user-guide.md`

## Design References

- `.devflow/design/README.md`
- `.devflow/design/Issue Trace Search.html`

## Task Evidence Index

| Task | Evidence                                |
| ---- | --------------------------------------- |
| t01  | `e01-feedback-domain-and-audit.md`      |
| t02  | `e02-feedback-api.md`                   |
| t03  | `e03-ai-self-assessment.md`             |
| t04  | `e04-structured-issue-api.md`           |
| t05  | `e05-feedback-ui-foundation.md`         |
| t06  | `e06-rating-assessment-ui.md`           |
| t07  | `e07-new-issue-modal-ui.md`             |
| t08  | `e08-knowledge-feedback-integration.md` |
| t09  | `e09-knowledge-feedback-validation.md`; this file summarizes Objective evidence |
