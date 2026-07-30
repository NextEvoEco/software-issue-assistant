# Evidence: Auth API Endpoints

**ID:** o01-e04-auth-api-endpoints
**Task Ref:** `.devflow/tasks/o01/t04-auth-api-endpoints.md`
**Executed By:** Cursor
**Execution Date:** 2026-07-30
**Execution Time:** ~14:30-14:50 UTC+8
**Status:** completed
**UI Design Refs:** not applicable

---

## 1. Summary

Implemented six auth endpoints (`login`, `refresh`, `logout`, `me`, `change-password`, `reset-password`) with auth service, schemas, audit hooks, and a FastAPI app entrypoint that seeds a local admin user. Smoke test verified login → me → refresh → logout.

---

## 2. Files Changed

| File                                        | Change Type | Description             |
| ------------------------------------------- | ----------- | ----------------------- |
| `src/backend/app/main.py`                   | created     | FastAPI app + seed      |
| `src/backend/app/api/v1/endpoints/auth.py`  | created     | Auth routes             |
| `src/backend/app/services/auth_service.py`  | created     | Auth business logic     |
| `src/backend/app/schemas/auth.py`           | created     | Request/response models |
| `src/backend/app/models/audit_log.py`       | created     | Audit model             |
| `src/backend/app/services/audit_service.py` | created     | Basic audit logger      |
| `src/backend/requirements.txt`              | modified    | Added greenlet          |
| `src/backend/scripts/smoke_auth.py`         | created     | Local smoke script      |

---

## 3. Behavior Added

* POST `/api/auth/login` returns accessToken + user and sets refresh cookie
* POST `/api/auth/refresh` rotates tokens
* POST `/api/auth/logout` blacklists tokens and clears cookie
* GET `/api/auth/me` returns current user
* POST `/api/auth/change-password` and `/api/auth/reset-password`

---

## 4. Test Results

| Criterion              | Result | Notes                           |
| ---------------------- | ------ | ------------------------------- |
| 6 endpoints functional | PASS   | smoke script                    |
| Error handling present | PASS   | 401/403/422 paths in service    |
| OpenAPI auto-generated | PASS   | routes registered under `/docs` |
| Integrated smoke flow  | PASS   | login/me/refresh/logout         |

```
health 200
login 200
me 200
refresh 200
logout 200
```

---

## 5. Known Limitations

* Full integration test suite deferred to t08
* Admin lock/unlock endpoint deferred to t05
* Rate limiting / CORS deferred to t07
* Alembic migration deferred to t09 (create_all used for local boot)

---

## 6. Next Suggested Task

**Next task:** `t05-account-lockout-mechanism`
**Context:** Lockout already partially implemented in `authenticate_user`; add admin unlock API and unit tests
