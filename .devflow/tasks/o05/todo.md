# O05 TODO：Knowledge Feedback 未完成項目

**建立日期：** 2026-08-01
**範圍：** `.devflow/tasks/o05/t01`–`t09`
**狀態：** needs-follow-up
**Objective：** `.devflow/objective/o05-knowledge-feedback.md`

## 1. 摘要

O05 的核心 backend/frontend 功能測試已通過：

- backend full pytest：`114 passed`
- frontend full vitest：`14 files / 36 tests passed`
- frontend build：PASS

但 O05 尚未達到 final closure，原因如下：

- 多語/i18n：O05 feedback、assessment、New Issue UI 仍有硬編碼英文文案，未接入 locale resources。
- Static gates：backend `ruff` 未安裝、backend `mypy app` 仍有 12 個 typing errors、frontend ESLint 缺 configuration。
- Browser/visual/a11y：Chrome/Edge、visual sweep、contrast/WCAG 2.1 AA 尚未有可重現驗收證據。
- Smoke：Docker Compose smoke flow 未執行，且 repo 目前未找到 compose 設定。
- Test warnings：frontend tests 通過但有 React `act(...)` 與 React Router v7 future flag warnings。

## 2. 多語未完成

### O05 UI 文案尚未接入 i18n

目前 i18n infrastructure 存在於：

- `src/frontend/src/i18n/config.ts`
- `src/frontend/src/i18n/locales/en.json`
- `src/frontend/src/i18n/locales/zh-TW.json`
- `src/frontend/src/i18n/locales/zh-CN.json`
- `src/frontend/src/i18n/locales/ja.json`
- `src/frontend/src/i18n/locales/ko.json`

但 O05 新增 UI 仍使用硬編碼英文，至少包含：

- `src/frontend/src/components/feedback/RatingPanel.tsx`
  - `AI self-assessment`
  - `Retry assessment`
  - `Thanks — your feedback was saved.`
  - `Rate this answer`
  - `Half-star steps map to a 1–10 score.`
  - `Comment (optional)`
  - `What should improve?`
  - `Submitting…`
  - `Submit Feedback`
- `src/frontend/src/components/feedback/NewIssueModal.tsx`
  - `New Issue`
  - `Loading preview…`
  - `Source (read-only)`
  - `Problem Trace fields`
  - `fields filled`
  - `Creating…`
  - `Create Issue`
- `src/frontend/src/components/feedback/TraceAnswerWithIssue.tsx`
  - `Issue {id} created`
- `src/frontend/src/components/chat/TraceAnswerCard.tsx`
  - `New Issue`
- `src/frontend/src/lib/feedbackValidation.ts`
  - feedback/issue validation errors are English-only.

### 多語 TODO

- [ ] Add O05 translation keys for feedback rating, assessment, issue modal, toast, validation, and API error fallback copy.
- [ ] Populate keys in `en`, `zh-TW`, `zh-CN`, `ja`, and `ko` locale JSON files.
- [ ] Refactor O05 components/hooks/helpers to use `useTranslation` or an equivalent translation boundary.
- [ ] Update O05 tests to verify at least one non-English locale for rating panel and New Issue modal.
- [ ] Confirm locale switching updates O05 UI without remounting or losing draft state unexpectedly.

## 3. Task-Level TODO

### t01：Feedback Domain and Audit

**Task:** `.devflow/tasks/o05/t01-feedback-domain-and-audit.md`
**Current status:** completed

已通過：

- Alembic upgrade
- feedback/assessment/issue persistence
- owner isolation
- feedback uniqueness

未完成 / follow-up：

- [ ] Backend `ruff` gate blocked：active Python environment does not have `ruff`.
- [ ] Backend `mypy app` fails with 12 cross-module typing errors.
- [ ] Decide whether t01 remains completed with static gate delegated to t09, or whether task checkbox wording should mark static gates as external follow-up.

### t02：Feedback API

**Task:** `.devflow/tasks/o05/t02-feedback-api.md`
**Current status:** completed

已通過：

- valid feedback submit/read
- validation and eligibility
- owner isolation and idempotency
- enqueue failure preserves feedback
- chat `answerId` contract

未完成 / follow-up：

- [ ] No task-specific functional gap found.
- [ ] Covered by t09 static/lint/browser final validation follow-up.

### t03：AI Self-assessment

**Task:** `.devflow/tasks/o05/t03-ai-self-assessment.md`
**Current status:** completed

已通過：

- deterministic fixture scoring
- success and idempotent re-run
- timeout/failure preserve feedback
- assessment get/retry API contract

未完成 / follow-up：

- [ ] No task-specific functional gap found.
- [ ] Covered by t09 static/lint/browser final validation follow-up.

### t04：Structured Issue API

**Task:** `.devflow/tasks/o05/t04-structured-issue-api.md`
**Current status:** completed

已通過：

- preview 13 fields/source/evidence
- stable `ISS-` ID
- idempotency
- invalid metadata rejection
- unsupported answer rejection
- owner isolation
- server-owned source/evidence references

未完成 / follow-up：

- [ ] No task-specific functional gap found.
- [ ] Covered by t09 static/lint/browser final validation follow-up.

### t05：Feedback UI Foundation

**Task:** `.devflow/tasks/o05/t05-feedback-ui-foundation.md`
**Current status:** completed

已通過:

- foundation tests: `2 files / 4 tests passed`
- frontend build
- typed hooks/state/API contracts
- eligibility and duplicate submit behavior

未完成 / follow-up：

- [ ] Frontend lint blocked because ESLint configuration is missing.
- [ ] O05 foundation validation/errors are English-only and not connected to locale resources.
- [ ] PowerShell `npm.ps1` is blocked by execution policy; validation uses `npm.cmd`.

### t06：Rating and Assessment UI

**Task:** `.devflow/tasks/o05/t06-rating-assessment-ui.md`
**Current status:** completed

已通過：

- rating/assessment tests
- trace-answer exclusion tests
- frontend build
- half-star, keyboard slider, comment counter, tags, pending/success/failure/retry states by component inspection

未完成 / follow-up：

- [ ] Rating/assessment UI text is hardcoded English and not localized.
- [ ] Frontend lint blocked because ESLint configuration is missing.
- [ ] Tests pass with React `act(...)` warnings.
- [ ] React Router v7 future flag warnings appear in related trace-answer tests.
- [ ] `light/dark`, responsive, contrast, Chrome/Edge, and WCAG acceptance lacks reproducible browser/visual/a11y evidence.
- [ ] Revisit task acceptance checkbox for visual/a11y if final evidence remains partial.

### t07：New Issue Modal UI

**Task:** `.devflow/tasks/o05/t07-new-issue-modal-ui.md`
**Current status:** completed

已通過：

- NewIssue tests
- feedback integration tests
- trace-answer/foundation tests
- frontend build
- preview load, 13 fields, read-only source/evidence, Esc, focus restore, stable ID toast

未完成 / follow-up：

- [ ] New Issue modal/toast text is hardcoded English and not localized.
- [ ] Frontend lint blocked because ESLint configuration is missing.
- [ ] Tests pass with React `act(...)` warnings.
- [ ] React Router v7 future flag warnings appear in related trace-answer tests.
- [ ] `light/dark`, responsive, contrast, Chrome/Edge, and WCAG acceptance lacks reproducible browser/visual/a11y evidence.
- [ ] Revisit task acceptance checkbox for visual/a11y if final evidence remains partial.

### t08：Knowledge Feedback Integration

**Task:** `.devflow/tasks/o05/t08-knowledge-feedback-integration.md`
**Current status:** completed

已通過：

- backend E2E: supported answer → feedback → assessment → issue
- assessment success/failure
- owner isolation
- idempotency
- clarifying exclusion
- no-learning retrieval regression
- frontend feedback → New Issue → toast flow
- frontend build

未完成 / follow-up：

- [ ] Frontend lint blocked because ESLint configuration is missing.
- [ ] Docker Compose smoke flow not run.
- [ ] Repository currently has no compose file for the smoke flow.
- [ ] Frontend integration test passes with React `act(...)` warnings.
- [ ] `src/backend/tests/data/knowledge_feedback_e2e_snapshot.json` is generated/updated by E2E; confirm whether it should be committed as stable evidence or ignored.

### t09：Knowledge Feedback Validation

**Task:** `.devflow/tasks/o05/t09-knowledge-feedback-validation.md`
**Current status:** needs-follow-up

已通過：

- backend full test suite: `114 passed`
- frontend full vitest suite: `14 files / 36 tests passed`
- frontend build
- English docs exist in `docs/tech/` and `docs/guide/`
- Traditional Chinese DevFlow evidence exists under `.devflow/evidence/o05/`

未完成 / follow-up：

- [ ] Install/configure backend `ruff` or adjust backend quality gate.
- [ ] Resolve backend `mypy app` errors.
- [ ] Add frontend ESLint configuration or adjust `npm run lint`.
- [ ] Add/recover Docker Compose smoke flow if it remains part of final validation.
- [ ] Add reproducible Chrome/Edge browser validation.
- [ ] Add visual screenshot comparison or manual evidence artifact.
- [ ] Add contrast/WCAG 2.1 AA evidence.
- [ ] Resolve or document React `act(...)` warnings.
- [ ] Resolve or document React Router v7 future flag warnings.
- [ ] Keep O05 Objective as `needs-follow-up` until the above validation gaps are closed.

## 4. Suggested Execution Order

1. Fix multilingual O05 UI strings and tests.
2. Add frontend ESLint configuration and re-run `npm.cmd run lint`.
3. Install/configure backend `ruff`, then re-run `python -m ruff check .`.
4. Fix `python -m mypy app` errors or scope mypy configuration intentionally.
5. Add browser/visual/a11y validation harness, preferably Playwright, for Chrome/Edge and WCAG evidence.
6. Decide whether Docker Compose smoke is required now; add compose files or remove that gate from O05 t09.
7. Re-run full O05 validation and update `t09`, `e09`, `e01`, Objective, and status.

## 5. Current Closure Decision

O05 should remain **needs-follow-up** until t09 final validation gaps are resolved.

Tasks t01–t08 may remain functionally completed, but their evidence contains delegated follow-ups for static gates, lint, warnings, multilingual coverage, and browser/a11y proof.
