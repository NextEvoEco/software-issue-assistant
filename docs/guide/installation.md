# Installation

> **Language:** en
> **Status:** Verified against `src/backend/pyproject.toml`, `src/backend/app/core/config.py`,
> `src/backend/app/main.py`, and `src/frontend/package.json`. Commands were run during the o00 system
> test (`docs/reports/tests/o00-system-test.md`).

---

## System Requirements

### Backend

- **Runtime:** Python `>=3.12,<3.14` (declared in `src/backend/pyproject.toml`; the suite also runs
  green on 3.13).
- **Operating systems:** cross-platform (developed and tested on Windows 11; macOS/Linux supported).
- **Package manager:** `pip` (a `pyproject.toml`-driven editable install).
- **Resource requirements:** modest; SQLite and an in-memory vector store by default.

### Frontend

- **Runtime:** Node.js (LTS or newer; tested on v24). React 18 + TypeScript 5 + Vite 7.
- **Package manager:** `npm` (a committed `package-lock.json` is present).

---

## Required Tools

### Python 3.12+

```bash
python --version    # expect Python 3.12.x or 3.13.x
```

Install from https://www.python.org/downloads/.

### Node.js + npm

```bash
node --version      # expect a recent LTS (v20+); tested on v24
npm --version
```

Install from https://nodejs.org/.

---

## Get The Source

```bash
git clone https://github.com/NextEvoEco/software-issue-assistant.git
cd software-issue-assistant
```

---

## Install Dependencies

### Backend

```bash
cd src/backend
python -m pip install -e ".[dev]"
```

**What this installs:** runtime deps `fastapi`, `pydantic-settings`, `email-validator`, `uvicorn`
plus the `dev` extra (`httpx`, `pytest`). The optional `vector` extra adds `chromadb`:

```bash
python -m pip install -e ".[dev,vector]"   # optional: real ChromaDB instead of in-memory fallback
```

**Verify:**

```bash
python -m pytest -q
```

Expected result: `73 passed`.

### Frontend

```bash
cd ../frontend
npm install
```

**Verify:**

```bash
npm test -- --run
```

Expected result: `40 passed` (17 files).

---

## Configure For First Run

The backend requires a `JWT_SECRET` of at least 32 characters (`src/backend/app/core/config.py`).
Create `src/backend/.env`:

```bash
cd ../backend
printf 'JWT_SECRET=please-change-me-to-a-32char-minimum-secret\n' > .env
```

See [configuration.md](configuration.md) for all variables (LLM provider secrets, SMTP, storage paths).

---

## Start The System

### Backend

```bash
cd src/backend
python -m uvicorn app.main:app --reload
```

Expected result: Uvicorn serves on `http://127.0.0.1:8000`. The app object is `app` in
`src/backend/app/main.py` (`app = create_app()`).

### Frontend

```bash
cd src/frontend
npm run dev
```

Expected result: Vite serves the SPA on `http://localhost:5173`.

---

## Smoke Test

```bash
curl http://127.0.0.1:8000/api/health
```

Expected result:

```json
{"ok":true,"error":null,"data":{"status":"ok","service":"Software Issue Assistant","environment":"local"}}
```

---

## Troubleshooting

### Backend fails to start with a validation error for `jwt_secret`

- **Likely cause:** `JWT_SECRET` is unset or shorter than 32 characters.
- **Fix:** set a 32+ character value in `src/backend/.env` (see [configuration.md](configuration.md)).
- **Verify:** the server starts and `/api/health` returns `ok`.

### "chromadb" is not installed

- **Likely cause:** the optional `vector` extra was not installed.
- **Fix:** this is fine for development — the vector store falls back to an in-memory backend. For a
  persistent store, install `.[dev,vector]`.
- **Verify:** upload → process → search retrieval still works in tests.

### `pip install -e` cannot find the project

- **Likely cause:** you are not in `src/backend` (the directory that contains `pyproject.toml`).
- **Fix:** `cd src/backend` first.

---

## Next Steps

- Configure the application: [configuration.md](configuration.md)
- Deploy the system: [deployment.md](deployment.md)
- Learn the product workflow: [user-guide.md](user-guide.md)
