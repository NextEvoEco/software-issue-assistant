# User And Operator Guide

> **Language:** en
> **Status:** Written from the implemented source in `src/backend` and `src/frontend` (objective
> `o00`, tasks t01–t22 complete). Where the shipped code is a foundation that a later integration
> completes, the text says so explicitly rather than describing planned behavior as shipped.

---

## What this product is

Software Issue Assistant is a self-hosted, AI-assisted software support consultation system for FAE,
CTS, and technical support engineers. It turns uploaded support documents into evidence-backed
**Problem Trace** answers over 15 fixed RAG fields, and captures feedback and New Issue records to
improve the knowledge base.

The repository ships two runnable parts:

- **Backend** — a Python 3.12 + FastAPI REST API (`src/backend`) with SQLite storage, a ChromaDB
  vector adapter (in-memory fallback), JWT auth, and admin-configurable OpenAI/Claude/Ollama and SMTP.
- **Frontend** — a React + TypeScript SPA (`src/frontend`, Vite) with the full navigation shell and
  every feature screen.

> Implementation honesty: the frontend feature screens are presentational (local/seeded state) and
> are not yet wired to the backend endpoints. The functional, tested surface is the REST API. See
> each task's evidence under `docs/workflow/evidence/o00-t*.md` and the system test report
> `docs/reports/tests/o00-system-test.md`.

---

## Files

| File | Purpose |
| ---- | ------- |
| [installation.md](installation.md) | Clean-machine setup: install, first run, smoke test. |
| [configuration.md](configuration.md) | `.env` variables, LLM/SMTP setup, storage paths. |
| [deployment.md](deployment.md) | Local self-hosted run, build, health checks, backup. |
| [user-guide.md](user-guide.md) | Roles, navigation, feature workflows, API usage. |
| [repo-structure.md](repo-structure.md) | Repository layout and where things live. |

---

## Quick start

```bash
git clone https://github.com/NextEvoEco/software-issue-assistant.git
cd software-issue-assistant

# Backend
cd src/backend
python -m pip install -e ".[dev]"
printf 'JWT_SECRET=please-change-me-to-a-32char-minimum-secret\n' > .env
python -m uvicorn app.main:app --reload      # http://127.0.0.1:8000

# Frontend (separate terminal)
cd ../frontend
npm install
npm run dev                                    # http://localhost:5173
```

Verify the backend: `curl http://127.0.0.1:8000/api/health` → `{"ok":true,"error":null,"data":{"status":"ok",...}}`.

---

## Completion Checklist

- [x] Commands have been run successfully against the current repository (see
  `docs/reports/tests/o00-system-test.md`).
- [x] Links point to existing files.
- [x] UI descriptions match the current product (and note presentational vs wired behavior).
- [x] Placeholders are replaced or explicitly marked.
