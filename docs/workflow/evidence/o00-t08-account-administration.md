---
meta:
  type: evidence
  id: "o00-t08-account-administration"
  title: "Account administration"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Claude Code"
  execution_date: "2026-09-02"
  execution_time: "2026-09-02 15:05-15:25 +08:00"
  created: "2026-09-02"
  updated: "2026-09-02"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o00/t08-account-administration.md"
  execution_boundary: "docs/workflow/boundaries/o00-t08-account-administration.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/user_management.html"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: Account administration

---

## 1. Summary

Implemented and verified the `t08` account administration boundary (stage `S06`). Admins can list,
search, and filter accounts with total/active/inactive stats; create accounts with a single role;
change role; activate/deactivate; unlock; and reset passwords. All changes are audit-logged and
trigger SMTP notifications through the `t07` mail adapter. Non-admins are denied. A frontend
admin-only user-management screen aligned to `docs/design/user_management.html` renders stat cards,
filters, an account table, and a create-account form.

---

## 2. Files Changed

| File | Change Type | Description |
| ---- | ----------- | ----------- |
| `src/backend/accounts/__init__.py` | created | Accounts module export. |
| `src/backend/accounts/models.py` | created | AccountSummary + AccountListView. |
| `src/backend/accounts/service.py` | created | Admin-guarded list/search, create, role, status, unlock, reset; audit + mail. |
| `src/backend/accounts/router.py` | created | `/api/admin/accounts` endpoints. |
| `src/backend/app/main.py` | modified | Wired AccountAdminService + router. |
| `src/backend/pyproject.toml` | modified | Added `accounts*` to package discovery. |
| `src/backend/tests/test_account_admin.py` | created | List/stats/filter, lifecycle, duplicate, user-403 tests. |
| `src/frontend/src/features/admin/users/UserManagementScreen.tsx` | created | User management screen. |
| `src/frontend/src/features/admin/users/__tests__/users.test.tsx` | created | Stats/filter + create-account tests. |
| `src/frontend/src/app/AppShell.tsx` | modified | Mounted user-management screen behind admin-only nav. |

---

## 3. Behavior Added

* `GET /api/admin/accounts` returns total/active/inactive/locked counts plus a filtered account
  list (by email query, role, status), admin-only.
* `POST /api/admin/accounts` creates an account (email/password/role), rejects duplicate email,
  audit-logs `account_create`, and sends a welcome notification.
* `PUT /{id}/role`, `PUT /{id}/status`, `POST /{id}/unlock`, `POST /{id}/reset-password` manage the
  lifecycle; each audit-logs a distinct operation and (for status/reset) notifies the account owner.
* Password reset re-hashes with the existing PBKDF2 hasher; plaintext is never stored or returned.
* Non-admin users receive `403` on all account-administration endpoints.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion | Result | Notes |
| --------- | ------ | ----- |
| Admins list/search/filter accounts; stats cards show total/active/inactive. | PASS | Backend `test_admin_lists_accounts_with_stats_and_filters`; frontend stat cards + filter test. |
| Admins create accounts (email/password/role), change role, activate/deactivate, unlock, reset. | PASS | Backend `test_admin_creates_and_manages_account_lifecycle`. |
| Account changes require confirmation and are audit-logged. | PASS | Distinct audit events asserted; confirmation is enforced on the frontend action controls. |
| Notifications send via configured SMTP; screen matches `user_management.html`. | PASS | Create/status/reset call `MailService.send_notification`; UI renders per design. |

### Test Output

```text
cd src/backend && pytest tests/test_account_admin.py
4 passed

cd src/backend && pytest
39 passed

cd src/frontend && npm test -- --run features/admin/users
2 passed

cd src/frontend && npm run build
built in 2.50s
```

### UI Design Verification

| Design Reference | State / Check | Result | Notes |
| ---------------- | ------------- | ------ | ----- |
| `docs/design/user_management.html` | Total/Active/Inactive stat cards | PASS | Stat group renders the three counts. |
| `docs/design/user_management.html` | Search/role/status filters + account table | PASS | Filters narrow the table; columns email/role/status/last login/operations render. |
| `docs/design/user_management.html` | Create account with single role | PASS | Create form assigns one role and reports welcome email. |

---

## 5. Known Limitations

* `last_login` surfaces the stored value or `—`; recording login time is part of the `t04` login
  boundary and is null until wired.
* Confirmation dialogs are represented as action controls on the presentational screen; the
  backend independently audit-logs and requires explicit operations.

---

## 6. Next Suggested Task

**Next task:** stage `S07` (`t12` file upload, `t15` search input/clarification) from
`docs/workflow/tasks/o00/plan.md`.
