---
meta:
  type: evidence
  id: "o00-t04-user-login-session"
  title: "User login & JWT session"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Codex"
  execution_date: "2026-09-02"
  execution_time: "2026-09-02 13:38-13:57 +08:00"
  created: "2026-09-02"
  updated: "2026-09-02"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o00/t04-user-login-session.md"
  execution_boundary: "docs/workflow/boundaries/o00-t04-user-login-session.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/login.html"
    - "docs/design/logout_confirmation.html"
    - "docs/design/account_locked.html"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: User login & JWT session

---

## 1. Summary

Implemented the `t04` login/session foundation. Backend auth now supports PBKDF2-HMAC password
hashing, active/inactive/locked account gates, HMAC-SHA256 JWT issue/validation with explicit
expiration, and `/api/auth/login`, `/api/auth/session`, `/api/auth/logout` routes using the shared
API envelope. Frontend auth screens now render login, invalid/inactive states, logout confirmation,
and account locked state within the existing SPA shell.

---

## 2. Files Changed

| File                                                     | Change Type | Description                                                                    |
| -------------------------------------------------------- | ----------- | ------------------------------------------------------------------------------ |
| `src/backend/auth/__init__.py`                           | created     | Auth module exports.                                                           |
| `src/backend/auth/models.py`                             | created     | Account status and authenticated user models.                                  |
| `src/backend/auth/security.py`                           | created     | PBKDF2-HMAC password hashing and verification.                                 |
| `src/backend/auth/jwt.py`                                | created     | JWT issue and validation with HMAC-SHA256 and expiration enforcement.          |
| `src/backend/auth/service.py`                            | created     | Login/session service with active, inactive, and locked account gates.         |
| `src/backend/auth/router.py`                             | created     | Login, session, and logout API routes.                                         |
| `src/backend/app/core/config.py`                         | modified    | Added JWT expiration and database path settings.                               |
| `src/backend/app/main.py`                                | modified    | Wired auth service and auth routes into app startup.                           |
| `src/backend/pyproject.toml`                             | modified    | Added `email-validator` and explicit package discovery for `app*` and `auth*`. |
| `src/backend/tests/test_login_session.py`                | created     | Backend auth/session tests.                                                    |
| `src/frontend/src/features/auth/AuthScreens.tsx`         | created     | Login, logout confirmation, and account locked UI states.                      |
| `src/frontend/src/features/auth/__tests__/auth.test.tsx` | created     | Frontend auth flow tests.                                                      |
| `src/frontend/src/app/AppShell.tsx`                      | modified    | Integrated auth routes and session state into the app shell.                   |
| `src/frontend/src/app/styles.css`                        | modified    | Added auth screen, dialog, locked-state, callout, and responsive styles.       |
| `src/frontend/src/app/__tests__/shell.test.tsx`          | modified    | Updated shell tests for real login form flow.                                  |
| `docs/workflow/tasks/o00/t04-user-login-session.md`      | modified    | Marked task status as completed.                                               |

---

## 3. Behavior Added

* Active accounts can authenticate with email/password and receive a JWT bearer session.
* Invalid credentials return an authentication error without returning plaintext password data.
* Inactive accounts cannot obtain a session.
* Locked accounts receive locked-state response data without a token.
* Sessions validate bearer tokens and reject expired tokens.
* Frontend login, logout confirmation/cancel, logout redirect, and locked account screens render
  according to the referenced auth designs.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion                                                                                   | Result | Notes                                                                                                            |
| ------------------------------------------------------------------------------------------- | ------ | ---------------------------------------------------------------------------------------------------------------- |
| Valid credentials on an active account log in and redirect to the authenticated app.        | PASS   | Backend login returns token/user; frontend redirects to Problem Trace Search.                                    |
| Invalid credentials show an error state; login screen matches `login.html`.                 | PASS   | Backend returns `authentication_failed`; frontend shows `Invalid credentials.` within the login form.            |
| JWT sessions validate; expired sessions are rejected and return to login.                   | PASS   | Backend validates bearer session and rejects expired token. Frontend keeps unauthenticated users on login.       |
| Logout confirms, clears session, redirects to `/login`; cancel keeps session.               | PASS   | Frontend confirmation dialog tests cover cancel and confirm paths; backend logout returns logged-out state.      |
| Inactive users cannot log in; locked users see the locked screen per `account_locked.html`. | PASS   | Backend rejects inactive accounts and returns locked state for locked accounts; frontend renders locked details. |

### Test Output

```text
First backend run:
cd src/backend
pytest tests/test_login_session.py

2 failed, 4 passed
Failures: locked response attempted to pass status_code into success_response; invalid credential
message contained the word "password".

First frontend run:
cd src/frontend
npm test -- features/auth

3 failed
Failures: tests selected the topbar Sign in button and form Sign in button ambiguously.

Final backend task test:
cd src/backend
pytest tests/test_login_session.py

6 passed in 4.72s

Final frontend task test:
cd src/frontend
npm test -- features/auth

3 passed in 8.88s

Regression checks:
cd src/frontend && npm test -- shell.test.tsx
4 passed in 8.57s

cd src/frontend && npm run build
built in 3.46s

cd src/backend && pytest
17 passed in 12.85s
```

### UI Design Verification

| Design Reference                       | State / Check                                                  | Result | Evidence / Notes                                                                              |
| -------------------------------------- | -------------------------------------------------------------- | ------ | --------------------------------------------------------------------------------------------- |
| `docs/design/login.html`               | Login form, invalid credential state, account-state side panel | PASS   | Implemented form labels, muted helper link, callout states, and responsive two-column layout. |
| `docs/design/logout_confirmation.html` | Dialog role, cancel path, confirm logout path                  | PASS   | Frontend test verifies cancel keeps session and confirm clears session.                       |
| `docs/design/account_locked.html`      | Locked state details and recovery actions                      | PASS   | Frontend test verifies locked account screen and details render.                              |

---

## 5. Known Limitations

* Password hashing uses PBKDF2-HMAC as the task-approved bcrypt-equivalent path; a future security
  hardening task may replace it with bcrypt/argon2 if that dependency is explicitly selected.
* Frontend auth uses an in-shell deterministic auth simulation until a later API client task wires
  real backend calls.
* Audit event persistence is intentionally out of scope for `t04`; `t06` owns audit internals.

---

## 6. Next Suggested Task

**Next task:** `S04` (`t05-authorization-protected-routes`, `t06-audit-logging`,
`t11-personal-settings`)
**Context:** `t04` provides authenticated user/session primitives consumed by authorization,
audit, and settings tasks.
