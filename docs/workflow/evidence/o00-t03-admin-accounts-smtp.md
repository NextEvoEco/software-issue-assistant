---
meta:
  type: evidence
  id: 'o00-t03-admin-accounts-smtp'
  title: 'Admin Account Management and SMTP-Backed Notifications'
  track: 'requirement'
  status: 'completed'
  author: human user
  generate: AI Model
  owner_role: 'quality-engineer'
  executed_by: 'Cursor (Grok 4.6)'
  execution_date: '2026-08-28'
  execution_time: '15:35-16:26 (UTC+8), approx. 50m (continued from T02 session)'
  created: '2026-08-28'
  updated: '2026-08-28'
refs:
  goal: 'docs/formulation/goals/g00-product-goals-roadmap.md'
  objective: 'docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md'
  requirements_baseline: 'srs'
  task: 'docs/workflow/tasks/o00/t03-admin-accounts-smtp.md'
  execution_boundary: 'docs/workflow/boundaries/o00-t03-admin-accounts-smtp.md'
  specifications:
    - 'docs/specs/srs.md'
    - 'docs/specs/sds.md'
    - 'docs/specs/sts.md'
    - 'docs/specs/cas.md'
    - 'docs/specs/cis.md'
    - 'docs/specs/css.md'
  primary: 'docs/workflow/tasks/o00/t03-admin-accounts-smtp.md'
  related:
    - 'docs/workflow/tasks/o00/plan.md'
    - 'docs/design/user_management.html'
    - 'docs/design/audit_log.html'
    - 'docs/design/smtp_settings.html'
    - 'docs/workflow/evidence/o00-t02-authentication-access-control.md'
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: Admin Account Management and SMTP-Backed Notifications

---

## 1. Summary

T03 extended the T02 audit contract onto SQLite (90-day prune), replaced the composition-root
recorder with `SqliteAuditRecorder`, and added admin-only account management, SMTP settings,
connection test, and notification send. Admins can list/filter accounts with
total/active/inactive/admin stats, create an account, change a single role, activate/deactivate,
unlock, and reset a password; each mutation opens a confirmation dialog before the API call.
Mail failure is audited as `MAIL_FAILED` and does not roll back the account change. SMTP
credentials are stored but never returned on GET (`password_configured` only). A `user` account
cannot see admin rail entries and is refused at `/users` with Forbidden. Verification is 130
passing backend tests (15 skipped by design), 50 passing frontend tests, and 7 passing Playwright
specs covering `STS-TC-E2E-002`, with ruff, mypy `strict`, ESLint, TypeScript `strict`, Prettier,
and a production Vite build all clean.

---

## 2. Files Changed

### Backend

| File                                                      | Change Type | Description                                                                |
| --------------------------------------------------------- | ----------- | -------------------------------------------------------------------------- |
| `src/backend/app/domain/audit.py`                         | modified    | Extended T02 event types (`ACCOUNT_CREATED`, `MAIL_FAILED`, `SMTP_*`, …).  |
| `src/backend/app/persistence/schema.py`                   | modified    | `audit_events` (90-day prune) and single-row `smtp_settings`.              |
| `src/backend/app/persistence/audit_repository.py`         | created     | `SqliteAuditRecorder` with `record`, `query`, `summarize`, `recent`.       |
| `src/backend/app/persistence/smtp_settings_repository.py` | created     | SMTP row store; password never on public `SmtpSettings`.                   |
| `src/backend/app/services/account_admin.py`               | created     | List/create/role/status/unlock/reset; last-admin guard; mail-failure path. |
| `src/backend/app/services/smtp_settings.py`               | created     | Save, read (no password), test connection.                                 |
| `src/backend/app/services/audit_log.py`                   | created     | Admin query/summary over the shared recorder.                              |
| `src/backend/app/api/routes/admin.py`                     | created     | `/api/admin/accounts`, `/audit`, `/smtp` — all `require_admin`.            |
| `src/backend/app/api/router.py`                           | modified    | Mounted admin router.                                                      |
| `src/backend/app/api/dependencies.py`                     | modified    | SQLite audit + SMTP composition; `build_mail_sender` applies credentials.  |
| `src/backend/app/adapters/smtp_mailer.py`                 | modified    | Settings + `use_credentials()` only; no persistence import.                |
| `src/backend/app/adapters/contracts.py`                   | modified    | Mail/audit protocols as needed by T03.                                     |

### Frontend

| File                                                 | Change Type | Description                                                                           |
| ---------------------------------------------------- | ----------- | ------------------------------------------------------------------------------------- |
| `src/frontend/features/admin/UserManagementPage.tsx` | created     | List, stats, create/edit, confirmation dialog (`user_management.html`).               |
| `src/frontend/features/admin/AuditLogPage.tsx`       | created     | Range/type/actor/result filters, table, CSV (`audit_log.html`).                       |
| `src/frontend/features/admin/SmtpSettingsPage.tsx`   | created     | Host/port/username/password/encryption + test (`smtp_settings.html`).                 |
| `src/frontend/features/admin/AdminPageFrame.tsx`     | created     | Shared admin page chrome.                                                             |
| `src/frontend/features/admin/adminApi.ts`            | created     | Typed admin client calls.                                                             |
| `src/frontend/app/routes.tsx`                        | modified    | `/users`, `/audit`, `/smtp` behind `RequireAdmin`.                                    |
| `src/frontend/app/layouts/navigationDestinations.ts` | modified    | Admin-only Users / Audit Log / SMTP rail entries.                                     |
| `src/frontend/app/providers/SessionProvider.tsx`     | modified    | Exposes injected `client` for tests and pages.                                        |
| `src/frontend/app/styles/global.css`                 | modified    | Workspace/admin layout tokens used by the three screens.                              |
| `src/frontend/e2e/admin.spec.ts`                     | created     | `STS-TC-E2E-002` workflow.                                                            |
| `src/backend/tests/e2e_seed.py`                      | modified    | Added `operator.e2e@example.com` so lockout of `viewer.lee` does not break admin E2E. |

### Tests

| File                                                      | Change Type | Description                                                                    |
| --------------------------------------------------------- | ----------- | ------------------------------------------------------------------------------ |
| `src/backend/tests/test_account_admin.py`                 | created     | List/filter, mail-failure non-rollback, role/status audit, SMTP password hide. |
| `src/backend/tests/test_admin_api.py`                     | created     | Admin API, 403 for `user`, SMTP GET never returns password.                    |
| `src/frontend/features/admin/UserManagementPage.test.tsx` | created     | Stats, list fields, create confirmation.                                       |
| `src/frontend/features/admin/AuditLogPage.test.tsx`       | created     | Admin-only log columns.                                                        |
| `src/frontend/features/admin/SmtpSettingsPage.test.tsx`   | created     | Settings fields and test action.                                               |

---

## 3. Behavior Added

* An admin can list accounts and filter by email, role, and status, with total/active/inactive/admin counts.
* Create, single-role change, activate, deactivate, unlock, and password reset each require UI confirmation, then persist and emit an audit event.
* The last remaining admin cannot be demoted or deactivated.
* Audit events store timestamp, actor email, event type, result, IP, and detail; only admin can read them; records older than 90 days are pruned.
* Admin can save SMTP host, port, username, password, and encryption, and run a connection test. GET/PUT responses never include the password.
* Welcome and password-reset mail go through the configured SMTP adapter. A delivery failure is recorded (`MAIL_FAILED`) and does not undo the account operation.
* A `user` account has no admin rail destinations and is redirected to Forbidden when visiting `/users`.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion                                                                                                                   | Result | Notes                                                                                                       |
| --------------------------------------------------------------------------------------------------------------------------- | ------ | ----------------------------------------------------------------------------------------------------------- |
| Admin can view and search/filter accounts with total/active/inactive stats matching `user_management.html`                  | PASS   | API + `UserManagementPage.test.tsx` + Playwright list. Admin count is also shown.                           |
| Admin can create, change a single role, activate, deactivate, unlock, and reset password; each change needs confirmation    | PASS   | Confirmation dialog in UI tests and Playwright create; service/API tests cover role, status, unlock, reset. |
| Login and account/role changes record timestamp, user, type, result, and IP; audit is admin-only, matching `audit_log.html` | PASS   | SQLite recorder + `AuditLogPage` + admin API 403 for `user`.                                                |
| Admin can set SMTP host/port/username/password/encryption and test the connection, matching `smtp_settings.html`            | PASS   | Unit/API + Playwright save/test (invalid host shows an alert).                                              |
| Welcome/reset mail uses configured SMTP; mail failure is recorded and does not block the account operation                  | PASS   | `test_mail_failure_is_recorded_and_does_not_roll_back_create`.                                              |

### STS Coverage

| Trace ID                                          | Implementing file                            | Result                                      |
| ------------------------------------------------- | -------------------------------------------- | ------------------------------------------- |
| `STS-TC-INT-001` (account/role-change audit half) | `test_account_admin.py`, `test_admin_api.py` | PASS                                        |
| `STS-TC-INT-002`                                  | `test_account_admin.py`, `test_admin_api.py` | PASS                                        |
| `STS-TC-E2E-002`                                  | `src/frontend/e2e/admin.spec.ts`             | PASS (2 tests; 7 Playwright total with T02) |

### Test Output

```
$ .venv/Scripts/python -m pytest
130 passed, 15 skipped in 13.31s

$ .venv/Scripts/python -m ruff check src
All checks passed!
$ .venv/Scripts/python -m mypy
Success: no issues found in 41 source files

$ npm test
 Test Files  12 passed (12)
      Tests  50 passed (50)

$ npx playwright test
  7 passed (15.5s)

$ npm run lint && npm run typecheck && npm run format:check && npm run build
(no errors; Vite production build succeeded)
```

Playwright first run of the admin list assertion failed on a strict-mode duplicate
(`wei.chen@example.com` in both the signed-in identity and the table). The locator was
narrowed to `getByRole('row', …)` and the suite was re-run to 7 passed.

### UI Design Verification

| Design Reference                   | State / Check                                              | Result | Evidence / Notes                                             |
| ---------------------------------- | ---------------------------------------------------------- | ------ | ------------------------------------------------------------ |
| `docs/design/user_management.html` | Stats, list fields, Add User, confirmation before mutation | PASS   | `UserManagementPage.test.tsx`, Playwright                    |
| `docs/design/audit_log.html`       | Timestamp, user, type, details, IP, result; 90-day range   | PASS   | `AuditLogPage.test.tsx`, Playwright                          |
| `docs/design/smtp_settings.html`   | Host/port/username/password/encryption, save, test         | PASS   | `SmtpSettingsPage.test.tsx`, Playwright alert on failed test |
| `docs/design/forbidden.html`       | `user` visiting `/users`                                   | PASS   | Playwright admin-denied spec                                 |

No intentional design deviation was recorded.

---

## 5. Known Limitations

* **SMTP test against a real provider is not part of the automated suite.** Playwright uses `smtp.invalid.example` and asserts an error alert. Integration uses `FakeMailSender`.
* **`InMemoryAuditRecorder` remains** for isolated T02 service tests; the application composition root and API tests use SQLite.
* **Last-admin guard is implemented in the service** (`last_admin` reason) but does not have a dedicated unit test of its own.
* **Playwright worker 1 and re-seed:** auth lockout still locks `viewer.lee@example.com`. Admin forbidden checks use `operator.e2e@example.com`.

---

## 6. Next Suggested Task

**Next task:** `T04 personal-settings` — Personal settings and preferences
(`docs/workflow/tasks/o00/t04-personal-settings.md`).

**Context:** T03 and T04 both depend only on T02; the plan allows either order. SMTP password
must stay off GET. Do not import persistence from `smtp_mailer` (layering test). Apply SMTP
credentials in the composition root via `use_credentials()`. Keep using
`.venv\Scripts\python.exe`.
