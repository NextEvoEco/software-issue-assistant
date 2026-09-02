---
meta:
  type: evidence
  id: "o00-t05-authorization-protected-routes"
  title: "Authorization & protected routes"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Codex"
  execution_date: "2026-09-02"
  execution_time: "2026-09-02 14:00-14:15 +08:00"
  created: "2026-09-02"
  updated: "2026-09-02"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o00/t05-authorization-protected-routes.md"
  execution_boundary: "docs/workflow/boundaries/o00-t05-authorization-protected-routes.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/forbidden.html"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: Authorization & protected routes

---

## 1. Summary

Implemented and verified the shared authorization foundation for `t05`. Backend code now enforces
session-required access, admin-only access, one-role-per-user validation, and current-user ownership
checks. Frontend code now resolves route access, redirects unauthenticated protected routes to the
login screen, hides admin-only navigation for non-admin users, and renders a forbidden screen aligned
to `docs/design/forbidden.html`.

---

## 2. Files Changed

| File                                                                         | Change Type | Description                                                 |
| ---------------------------------------------------------------------------- | ----------- | ----------------------------------------------------------- |
| `src/backend/auth/authz/__init__.py`                                         | created     | Authorization package exports.                              |
| `src/backend/auth/authz/policy.py`                                           | created     | Role validation, admin-role guard, ownership guard, details. |
| `src/backend/auth/authz/router.py`                                           | created     | Protected authorization probe routes for backend tests.      |
| `src/backend/auth/service.py`                                                | modified    | Enforced supported single-role values during user creation.  |
| `src/backend/app/main.py`                                                    | modified    | Mounted authorization routes.                               |
| `src/backend/pyproject.toml`                                                 | modified    | Included new backend packages in package discovery.          |
| `src/backend/tests/test_authorization.py`                                    | created     | Backend authorization tests.                                 |
| `src/frontend/src/features/auth/RouteGuards.tsx`                             | created     | Route access resolver and forbidden screen.                  |
| `src/frontend/src/features/auth/route-guards/__tests__/route-guards.test.tsx` | created     | Frontend route guard and forbidden screen tests.             |
| `src/frontend/src/features/auth/AuthScreens.tsx`                             | modified    | Added user IDs and normal-user shell login fixture.          |
| `src/frontend/src/app/AppShell.tsx`                                          | modified    | Added protected route resolution and admin-only nav gating.  |
| `src/frontend/src/app/styles.css`                                            | modified    | Added forbidden screen and shared pill/tag styles.           |
| `docs/workflow/tasks/o00/t05-authorization-protected-routes.md`              | modified    | Marked task and acceptance criteria completed.               |

---

## 3. Behavior Added

* Backend protected routes reject missing or invalid bearer sessions.
* Admin-only backend operations return 403 for users whose role is not `admin`.
* Forbidden responses include required role, current role, return path, and contact-admin details.
* Current-user ownership checks prevent users from accessing another user's personal data boundary.
* Frontend unauthenticated protected-route access returns users to the login screen.
* Frontend admin-only navigation is visible to admins and hidden from normal users.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion                                                                         | Result | Notes                                                                        |
| --------------------------------------------------------------------------------- | ------ | ---------------------------------------------------------------------------- |
| Protected backend APIs reject unauthorized requests; admin-only ops reject non-admins. | PASS   | `test_authorization.py` covers missing session, admin allow, and user denial. |
| Unauthenticated users hitting protected pages redirect to `/login`.                | PASS   | App shell route resolver and shell test keep protected pages behind login.    |
| Permission failures return 403; forbidden screen matches `forbidden.html`.         | PASS   | Backend returns `authorization_failed`; frontend renders 403 role/contact UI. |
| Personal-data ops enforce current-user ownership.                                  | PASS   | Ownership probe denies access to another user ID.                             |
| A user holds only one role at a time.                                              | PASS   | Unsupported compound role value is rejected.                                  |

### Test Output

```text
cd src/backend && pytest tests/test_authorization.py
4 passed

cd src/frontend && npm test -- features/auth/route-guards
3 passed

cd src/backend && pytest
25 passed

cd src/frontend && npm test
13 passed

cd src/frontend && npm run build
passed
```

### UI Design Verification

| Design Reference             | State / Check                        | Result | Evidence / Notes                                                        |
| ---------------------------- | ------------------------------------ | ------ | ----------------------------------------------------------------------- |
| `docs/design/forbidden.html` | 403 code, required/current role tags | PASS   | Route guard test verifies `403`, `Required: Admin`, and `Current: User`. |
| `docs/design/forbidden.html` | Return and contact-admin actions     | PASS   | Route guard test verifies Go back button and `mailto:admin@example.com`. |
| `docs/design/forbidden.html` | Access denied user context           | PASS   | Forbidden screen renders the current user's email.                      |

---

## 5. Known Limitations

* Authorization probe routes exist to exercise the shared boundary before later feature endpoints
  consume it.
* Frontend route state is still the existing in-shell state model; a dedicated router dependency is
  not introduced in this task.

---

## 6. Next Suggested Task

**Next task:** `S05` from `docs/workflow/tasks/o00/plan.md`
**Context:** `t05` provides the shared role and ownership enforcement primitives consumed by later
admin, LLM, files, search, and feedback tasks.
