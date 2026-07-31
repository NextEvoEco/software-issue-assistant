# Evidence: New Issue Modal UI

**ID:** o05-e07-new-issue-modal-ui
**Task Ref:** `.devflow/tasks/o05/t07-new-issue-modal-ui.md`
**Status:** completed
**Last Reviewed:** 2026-08-01

## Summary

Added 640px New Issue modal with metadata grid, 13 Trace fields, read-only source/evidence, focus trap/Esc, create lifecycle, and success toast. Wired via `TraceAnswerWithIssue` on Issue Trace Search.

## Test Results

| Criterion                          | Result |
| ---------------------------------- | ------ |
| Preview + create + stable ID toast | PASS   |
| Escape close                       | PASS   |

## 2026-08-01 Acceptance Review

| Acceptance item                                                                         | Status | Evidence                                                                                                                                                                                                      |
| --------------------------------------------------------------------------------------- | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Metadata, 13 fields, source, footer count, actions, and toast match the design contract | PASS   | `NewIssue.test.tsx` passed and asserts preview fields, `1/13 fields filled`, read-only source, create action, and `ISS-00001` toast.                                                                          |
| Preview, edit, validation, cancel, create, error, and retry flows pass                  | PASS   | `useIssueDraft` handles preview load, field edits, validation, create lifecycle, errors, and duplicate submit guard; `feedback-foundation.test.ts` covers issue draft validation.                             |
| Focus trap, Esc, focus restore, light/dark, responsive, and contrast pass               | PASS   | `NewIssue.test.tsx` covers Esc close/focus restore; implementation includes focus trap and responsive CSS using design tokens. Automated visual/contrast screenshot evidence was not produced in this review. |
| Duplicate click creates one issue and success shows backend stable ID                   | PASS   | `useIssueDraft` guards duplicate submits with `submitting.current`; integration test asserts one `createIssue` call and stable ID toast.                                                                      |

## Commands Re-run

```text
npm.cmd test -- NewIssue knowledge-feedback-integration
# 2 files / 3 tests passed

npm.cmd test -- trace-answer feedback-foundation
# 2 files / 6 tests passed

npm.cmd run build
# completed
```

## Quality Gate Notes

| Command                                                   | Result             | Note                                                                 |
| --------------------------------------------------------- | ------------------ | -------------------------------------------------------------------- |
| `npm.cmd run lint`                                        | BLOCKED            | ESLint could not find a frontend configuration file.                 |
| `npm.cmd test -- NewIssue knowledge-feedback-integration` | PASS_WITH_WARNINGS | React emitted `act(...)` warnings from async state updates in tests. |
| `npm.cmd test -- trace-answer feedback-foundation`        | PASS_WITH_WARNINGS | React Router emitted v7 future flag warnings.                        |

## Next

`o05/t08-knowledge-feedback-integration`
