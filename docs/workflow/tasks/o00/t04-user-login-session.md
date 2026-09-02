---
meta:
  type: task
  id: "o00-t04-user-login-session"
  title: "User login & JWT session"
  track: "requirement"
  status: "completed"
  complexity: "M"
  estimated_duration: "3 days"
  source: "o00 task plan"
  author: human user
  generate: AI Model
  created: "2026-09-02"
  updated: "2026-09-02"
  owner_role: "software-engineer"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  execution_boundary: "docs/workflow/boundaries/o00-t04-user-login-session.md"
  evidence: "docs/workflow/evidence/o00-t04-user-login-session.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/login.html"
    - "docs/design/logout_confirmation.html"
    - "docs/design/account_locked.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t01-backend-app-skeleton.md"
    - "docs/workflow/tasks/o00/t02-persistence-retrieval-foundation.md"
    - "docs/workflow/tasks/o00/t03-frontend-app-shell.md"
  supersedes: []
  superseded_by: null
---

# Task: User login & JWT session

> Implementation Task. Its Execution Task Boundary is separate from all specification Boundaries.

---

## 1. Purpose

After this task, users authenticate with email/password, receive a JWT session with explicit
expiration, log out via confirmation, and are handled correctly across active/inactive/locked
account statuses — the identity foundation for all protected features (SDS-CMP-001).

---

## 2. Boundary

### In Scope

* Email/password login, bcrypt verification, JWT issuance/validation, expiration handling.
* Logout with confirmation dialog and redirect to `/login`.
* Account status gate (active/inactive/locked) and locked-state screen data.
* Login, logout confirmation, and account-locked screens per referenced designs.

### Out of Scope

* Authorization/role enforcement across APIs (t05) and account administration (t08).
* Audit persistence internals (t06) — this task emits login events to the audit boundary.

---

## 3. Must / Must Not

### Must

* Store passwords hashed (bcrypt/equivalent); never return plaintext (FR-AUTH-005, NFR-SEC-002).
* Use JWT, no Redis (FR-AUTH-003, NFR-PORT-001).

### Must Not

* Allow inactive/locked accounts to obtain a session (FR-AUTH-011).

## 4. Inputs

| Artifact | Source |
| -------- | ------ |
| Identity component design | docs/specs/sds.md (SDS-CMP-001) |
| Auth requirements | docs/specs/srs.md (FR-AUTH-001/002/003/005/011) |
| Login/logout/locked screens | docs/design/login.html, logout_confirmation.html, account_locked.html |

## 5. Outputs

| Artifact | Path |
| -------- | ---- |
| Login/session backend | src/backend/auth/ (login, jwt, session) |
| Login/logout/locked UI | src/frontend/src/features/auth/ |
| Test code | src/backend/tests/test_login_session.py, src/frontend/src/features/auth/__tests__/ |
| Execution Task Boundary | docs/workflow/boundaries/o00-t04-user-login-session.md |
| Evidence | docs/workflow/evidence/o00-t04-user-login-session.md |

## 6. Acceptance Criteria

* [ ] Valid credentials on an active account log in and redirect to the authenticated app.
* [ ] Invalid credentials show an error state; login screen matches `login.html`.
* [ ] JWT sessions validate; expired sessions are rejected and return to login.
* [ ] Logout confirms, clears session, redirects to `/login`; cancel keeps session.
* [ ] Inactive users cannot log in; locked users see the locked screen per `account_locked.html`.

## 7. Test Plan

```
cd src/backend && pytest tests/test_login_session.py
cd src/frontend && npm test -- features/auth
```

## 8. Notes

Emits login-attempt events consumed by t06 audit; account creation/unlock is t08.
