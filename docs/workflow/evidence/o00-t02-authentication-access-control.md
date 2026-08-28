---
meta:
  type: evidence
  id: 'o00-t02-authentication-access-control'
  title: 'Authentication, Session, and Access Control'
  track: 'requirement'
  status: 'completed'
  author: human user
  generate: AI Model
  owner_role: 'quality-engineer'
  executed_by: 'Cursor (Grok 4.6)'
  execution_date: '2026-08-28'
  execution_time: '14:15-15:35 (UTC+8), approx. 1h20m'
  created: '2026-08-28'
  updated: '2026-08-28'
refs:
  goal: 'docs/formulation/goals/g00-product-goals-roadmap.md'
  objective: 'docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md'
  requirements_baseline: 'srs'
  task: 'docs/workflow/tasks/o00/t02-authentication-access-control.md'
  execution_boundary: 'docs/workflow/boundaries/o00-t02-authentication-access-control.md'
  specifications:
    - 'docs/specs/srs.md'
    - 'docs/specs/sds.md'
    - 'docs/specs/sts.md'
    - 'docs/specs/cas.md'
    - 'docs/specs/cis.md'
    - 'docs/specs/css.md'
  primary: 'docs/workflow/tasks/o00/t02-authentication-access-control.md'
  related:
    - 'docs/workflow/tasks/o00/plan.md'
    - 'docs/design/login.html'
    - 'docs/design/logout_confirmation.html'
    - 'docs/design/account_locked.html'
    - 'docs/design/forbidden.html'
    - 'docs/design/ui-components.md'
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: Authentication, Session, and Access Control

---

## 1. Summary

T02 added email/password login, JWT sessions, logout with confirmation, backend-enforced
role authorization, bcrypt password hashing, and the three account statuses
(`active` / `inactive` / `locked`) including failed-login lockout. The SPA now routes
unsigned visitors to Sign In and signed-in visitors through an authenticated shell; a
wrong password stays on the form, an inactive account is reported distinctly, and a
locked account opens the Account Locked screen with the fields from the design. Every
protected API operation is authorized on the backend (`NFR-SEC-001`); hiding a control
in the rail is presentation only. Login, failed-login, lock, and logout events are
emitted through the shared audit contract T03 will persist. Verification is 110 passing
backend tests (13 skipped by design), 42 passing frontend tests, and 5 passing Playwright
specs covering `STS-TC-E2E-001`, with ruff, mypy `strict`, ESLint, TypeScript `strict`,
Prettier, and a production Vite build all clean.

---

## 2. Files Changed

### Backend

| File | Change Type | Description |
| ---- | ----------- | ----------- |
| `src/backend/app/domain/identity.py` | created | Roles, account status, session, lock-state records. |
| `src/backend/app/domain/authorization.py` | created | Pure `authorize()` decision (`STS-TC-UNIT-002`). |
| `src/backend/app/domain/audit.py` | created | Shared audit event vocabulary for T02 and T03. |
| `src/backend/app/adapters/password_hasher.py` | created | bcrypt hashing; plaintext never leaves this module. |
| `src/backend/app/adapters/jwt_tokens.py` | created | JWT issue/decode; expiry checked against the supplied clock. |
| `src/backend/app/adapters/audit_recorder.py` | created | In-memory recorder; T03 replaces the wiring with SQLite. |
| `src/backend/app/adapters/contracts.py` | modified | `PasswordHasher`, `SessionTokenCodec`, `AuditRecorder` protocols. |
| `src/backend/app/persistence/schema.py` | created | `user_accounts` table; idempotent `ensure_schema`. |
| `src/backend/app/persistence/user_repository.py` | created | SQLite translation of `UserAccount`. |
| `src/backend/app/services/auth_session.py` | created | Login, lockout, session resolve, logout audit (`CL-AUTH-001`). |
| `src/backend/app/api/security.py` | created | Bearer extraction, `current_identity`, `require_admin`. |
| `src/backend/app/api/routes/auth.py` | created | `/auth/login`, `/auth/session`, `/auth/logout`. |
| `src/backend/app/api/dependencies.py` | modified | Auth service composition root. |
| `src/backend/app/core/config.py` | modified | Session secret, TTL, lockout thresholds. |
| `requirements.txt` | modified | `bcrypt`, `PyJWT`, `email-validator` exact pins. |

### Frontend

| File | Change Type | Description |
| ---- | ----------- | ----------- |
| `src/frontend/shared/session/tokenStore.ts` | created | JWT persistence in `localStorage`. |
| `src/frontend/app/providers/SessionProvider.tsx` | created | Sign-in, sign-out, stored-token confirmation. |
| `src/frontend/features/auth/SignInPage.tsx` | created | Login form per `docs/design/login.html`. |
| `src/frontend/features/auth/LogoutConfirmationPage.tsx` | created | Dialog per `docs/design/logout_confirmation.html`. |
| `src/frontend/features/auth/AccountLockedPage.tsx` | created | Lock detail per `docs/design/account_locked.html`. |
| `src/frontend/features/auth/ForbiddenPage.tsx` | created | 403 per `docs/design/forbidden.html`. |
| `src/frontend/shared/ui/{Button,TextField,Callout,Tag,Dialog}.tsx` | created | Shared controls from the design catalog. |
| `src/frontend/app/routes.tsx` | modified | Auth vs unauth route trees. |
| `playwright.config.ts` | created | First E2E config; both servers against `var/e2e`. |
| `src/frontend/e2e/auth.spec.ts` | created | `STS-TC-E2E-001` workflow. |
| `.gitattributes` | created | LF line endings so Prettier is stable on Windows. |
| `.prettierignore` | created | Prettier scoped to frontend source, not adc Markdown. |

### Tests

| File | Change Type | Description |
| ---- | ----------- | ----------- |
| `src/backend/tests/test_auth_session_service.py` | created | `STS-TC-UNIT-001`. |
| `src/backend/tests/test_authorization.py` | created | `STS-TC-UNIT-002`. |
| `src/backend/tests/test_auth_api.py` | created | Login, session, logout, 403 (`STS-TC-INT-001` login half). |
| `src/frontend/features/auth/*.test.tsx` | created | Screen states and logout dialog a11y. |
| `src/backend/tests/e2e_seed.py` | created | Fixture accounts for Playwright. |

---

## 3. Behavior Added

* An active account with valid credentials receives a JWT and enters the authenticated shell.
* Invalid credentials stay on Sign In with a stated reason; the typed password is never put in a URL.
* Logout opens an accessible confirmation dialog; confirm ends the session and returns to `/login`; cancel and Escape keep it.
* Expired or rejected tokens send the visitor back to Sign In; a stored token is confirmed against `GET /api/auth/session` before it is trusted.
* Unauthenticated visits to protected routes redirect to `/login`. Unauthorized backend calls return 403 with required and current roles for the Forbidden screen.
* Passwords are stored as bcrypt hashes. Account status `inactive` cannot sign in. Five failed attempts lock the account for 15 minutes and open Account Locked with email, lock time, failure count, unlock time, back-to-sign-in, and contact-admin.
* One role per account. Admin-only rail entries are hidden from `user`; the backend still refuses the operation.
* Login, failed-login, lock, and logout events are emitted through `AuditEvent`. Persistence of that log is T03.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion | Result | Notes |
| --------- | ------ | ----- |
| Valid active credentials sign the user into the authenticated area | PASS | API, service, Vitest, and Playwright login workflow. |
| Invalid credentials show a failure state matching `login.html` | PASS | `SignInPage.test.tsx` and Playwright. |
| Logout confirmation dialog; confirm ends session; cancel keeps it | PASS | `LogoutConfirmationPage.test.tsx` and Playwright. |
| JWT with expiry; expired session returns to login | PASS | `JwtSessionTokenCodec` + `test_auth_session_service.py`. |
| Unauthenticated visitors redirect to `/login`; unauthorized API is 403; Forbidden shows both roles | PASS | `App.test.tsx`, `test_auth_api.py`, `ForbiddenPage.test.tsx`. |
| Passwords hashed; plaintext never exposed or logged | PASS | hasher + service tests assert no plaintext in audit detail. |
| Single role; admin UI hidden from `user`; backend refuses admin-only | PASS | `test_authorization.py`, `require_admin` 403 tests. |
| Locked account shows Account Locked; inactive cannot sign in | PASS | service, SignInPage, Playwright lockout spec. |

### STS Coverage

| Trace ID | Implementing file | Result |
| -------- | ----------------- | ------ |
| `STS-TC-UNIT-001` | `test_auth_session_service.py` | PASS |
| `STS-TC-UNIT-002` | `test_authorization.py` | PASS |
| `STS-TC-INT-001` (login/authorization half) | `test_auth_api.py` | PASS; account-change audit capture is T03 |
| `STS-TC-E2E-001` | `src/frontend/e2e/auth.spec.ts` | PASS (5 tests) |

### Test Output

```
$ .venv/Scripts/python -m pytest src/backend/tests -q
110 passed, 13 skipped in 8.03s

$ npm test
 Test Files  9 passed (9)
      Tests  42 passed (42)

$ npx playwright test
  5 passed (13.1s)

$ .venv/Scripts/python -m ruff check src/backend
All checks passed!
$ .venv/Scripts/python -m mypy src/backend
Success: no issues found in 42 source files
$ npm run lint && npm run typecheck && npm run format:check && npm run build
(no errors; Vite production build succeeded)
```

### UI Design Verification

| Design Reference | State / Check | Result | Evidence / Notes |
| ---------------- | ------------- | ------ | ---------------- |
| `docs/design/login.html` | Fields, Sign in, Forgot password, failure alert | PASS | `SignInPage.test.tsx` |
| `docs/design/logout_confirmation.html` | Dialog name, description, focus trap, Escape, Cancel, Log out | PASS | `LogoutConfirmationPage.test.tsx` |
| `docs/design/account_locked.html` | Email, locked at, attempts, unlocks at, back, contact admin | PASS | `AccountLockedPage.test.tsx`, Playwright |
| `docs/design/forbidden.html` | 403, required role, current role, Go back, Contact admin | PASS | `ForbiddenPage.test.tsx` |
| `docs/design/ui-components.md` | Dialog a11y, 40px buttons, 44px controls, focus ring | PASS | Shared Dialog/Button/TextField |

No deviation from the design contract was introduced.

---

## 5. Known Limitations

* **Audit storage is in-memory.** T02 emits events through `AuditRecorder`; T03 owns SQLite persistence and the admin log UI. Replacing `InMemoryAuditRecorder` in `app/api/dependencies.py` is the intended swap.
* **Account provisioning is not a product feature.** `AuthSessionService.provision_account` and `tests.e2e_seed` exist so T02 has accounts to authenticate. T03 owns create/list/manage.
* **Forgot password is a link only.** Delivery belongs to T03 SMTP.
* **Playwright lockout uses the seeded user account** (`viewer.lee@example.com`) and leaves it locked for the rest of that worker. Specs run with `workers: 1` and re-seed via global setup.

---

## 6. Next Suggested Task

**Next task:** `T03 admin-accounts-smtp` — Admin account management and SMTP-backed notifications
(`docs/workflow/tasks/o00/t03-admin-accounts-smtp.md`).

**Context:** Extend `app/domain/audit.py` rather than declaring a second event shape. Replace
`InMemoryAuditRecorder` at the composition root. Run backend commands through
`.venv/Scripts/python.exe`. Admin-only UI is a convenience; every admin route must use
`require_admin`. SMTP credentials must not appear on ordinary GET responses.
