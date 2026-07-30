# Evidence: Knowledge Feedback (Objective O05)

**ID:** o05-e01-knowledge-feedback
**Objective Ref:** `.devflow/objective/o05-knowledge-feedback.md`
**Task Ref:** `.devflow/tasks/o05/t09-knowledge-feedback-validation.md`
**Status:** completed
**Date:** 2026-07-30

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
| light/dark, responsive, keyboard, focus, contrast (component-level) | PASS   | CSS tokens + focus trap/Esc tests; manual browser pass noted as limited without headed Chrome/Edge in CI |
| Deterministic quality gates                                         | PASS   | backend 14 + frontend 13 targeted tests                                                                  |

## Commands

```text
cd src/backend
pytest tests/integration/test_feedback_api.py \
       tests/integration/test_issue_api.py \
       tests/integration/test_knowledge_feedback_e2e.py \
       tests/unit/test_assessment_worker.py \
       tests/unit/test_feedback_persistence.py -q
# 14 passed

cd src/frontend
npx vitest run feedback rating NewIssue knowledge-feedback trace-answer
npx tsc --noEmit
# 13 passed
```

## Documentation

- `docs/knowledge-feedback-api.md`
- `docs/issue-trace-conversation-api.md` (answerId / g05 pointer)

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
| t09  | this file                               |
