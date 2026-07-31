# Evidence: Local Testing And Validation

**ID:** o01-e10-local-testing-validation
**Task Ref:** `.devflow/tasks/o01/t10-local-testing-validation.md`
**Executed By:** Cursor
**Execution Date:** 2026-07-30
**Status:** completed
**UI Design Refs:** not applicable

---

## 1. Summary

Validated the O01 auth stack locally via ASGI script and a live Uvicorn process. Confirmed OpenAPI auth paths, login/me/refresh/logout flow, HttpOnly refresh cookie, security headers, login latency under 500ms, and concurrent request budget.

---

## 2. Files Changed

| File                                         | Change Type | Description             |
| -------------------------------------------- | ----------- | ----------------------- |
| `src/backend/scripts/validate_auth_local.py` | created     | Local validation script |

---

## 3. Behavior Added

* Repeatable local validation entrypoint for auth

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion            | Result | Notes                                 |
| -------------------- | ------ | ------------------------------------- |
| Endpoints functional | PASS   | validate script + live OpenAPI        |
| Boundary cases       | PASS   | wrong password, logout revoke         |
| Performance          | PASS   | login_ms=237; 20 parallel total 360ms |
| Security measures    | PASS   | HttpOnly cookie + security headers    |
| Logs complete        | PASS   | audit inserts observed in SQL logs    |
| OpenAPI/docs         | PASS   | `/docs` 200; 6 auth paths listed      |

### Test Output

```
login_ms=237.2
20 parallel failed-login calls total_ms=360.4 median_ms=16.6
VALIDATION_OK
Live: health 200, docs 200, auth paths present
```

---

## 5. Known Limitations

* Full 15-minute lockout wait not exercised live (covered by unit/integration tests with time manipulation)
* Rate-limit 429 behavior verified in unit tests; not stress-tested against live Uvicorn in this pass

---

## 6. Next Suggested Task

**Next task:** Begin O02 Login UI (or next planned objective)
**Context:** Default local admin is `admin@example.com` / `Admin!Passw0rd` (dev seed only)
