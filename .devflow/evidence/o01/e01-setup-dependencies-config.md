# Evidence: Setup Dependencies And Config

**ID:** o01-e01-setup-dependencies-config
**Task Ref:** `.devflow/tasks/o01/t01-setup-dependencies-config.md`
**Executed By:** Cursor
**Execution Date:** 2026-07-30
**Execution Time:** ~13:55-14:05 UTC+8
**Status:** completed
**UI Design Refs:** not applicable

---

## 1. Summary

Configured authentication-related backend dependencies and environment settings. Added `app/core/config.py` with Pydantic Settings v2, created `.env.example`, and verified Settings loads from a local `.env`. Core dependency install succeeds on Python 3.13; chromadb is deferred to `requirements-vector.txt` due to missing MSVC build tools.

---

## 2. Files Changed

| File                                                  | Change Type | Description                                               |
| ----------------------------------------------------- | ----------- | --------------------------------------------------------- |
| `src/backend/requirements.txt`                        | modified    | Bumped pins for Python 3.13; added PyJWT, bcrypt, slowapi |
| `src/backend/requirements-vector.txt`                 | created     | Optional chromadb install                                 |
| `src/backend/.env.example`                            | created     | Auth and app env template                                 |
| `src/backend/app/__init__.py`                         | created     | App package                                               |
| `src/backend/app/core/__init__.py`                    | created     | Core package                                              |
| `src/backend/app/core/config.py`                      | created     | Pydantic Settings config                                  |
| `.devflow/tasks/o01/t01-setup-dependencies-config.md` | modified    | Marked complete                                           |
| `.devflow/status.md`                                  | modified    | Switched to o01 execution                                 |
| `.devflow/memory.md`                                  | modified    | Recorded Python 3.13 / chromadb caveat                    |

---

## 3. Behavior Added

* Backend can load JWT, password, lockout, CORS, and rate-limit settings from environment variables
* Auth-related Python packages install without native build tools
* Developers have a documented `.env.example` for local setup

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion                                     | Result | Notes                                          |
| --------------------------------------------- | ------ | ---------------------------------------------- |
| .env.example contains required env vars       | PASS   | JWT, password, lockout, CORS included          |
| config.py reads from environment              | PASS   | `get_settings()` loaded values from `.env`     |
| Dependencies install without error            | PASS   | Core requirements only; chromadb optional      |
| Local development runnable without code edits | PASS   | Copy `.env.example` → `.env` and load settings |

### Test Output

```
Software Issue Assistant
HS256
15
5
['http://localhost:3000', 'http://localhost:5173']
```

### UI Design Verification

| Design Reference | State / Check | Result | Evidence / Notes |
| ---------------- | ------------- | ------ | ---------------- |
| n/a              | n/a           | SKIP   | Non-UI task      |

---

## 5. Known Limitations

* Chromadb not installed on this machine (needs MSVC / prefer Python 3.12 + 0.4.x)
* Dependency pins were raised for Python 3.13 compatibility vs original stack doc versions

---

## 6. Next Suggested Task

**Next task:** `t02-password-hash-verify` — implement bcrypt password hashing and validation
**Context:** Use `Settings.password_min_length` and `password_bcrypt_rounds` from config; prefer direct `bcrypt` usage if passlib/bcrypt version quirks appear
