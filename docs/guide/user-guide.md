# User Guide

> **Language:** en
> **Status:** Written from the implemented backend API (`src/backend`) and the SPA shell
> (`src/frontend/src/app/AppShell.tsx`). The SPA renders every screen but its feature screens are
> presentational (local/seeded state); the functional, tested surface is the REST API, so the
> workflows below use real endpoints. See `docs/reports/tests/o00-system-test.md`.

---

## Overview

Software Issue Assistant helps support engineers diagnose problems with evidence. Admins configure
an LLM provider and manage accounts; users upload support documents, run problem-centered searches,
receive structured 15-field Problem Trace answers with confidence and inline trace, rate answers,
and create New Issue records that enrich the knowledge base.

---

## Target Users

- **Admin** — configures LLM provider/model and SMTP, manages accounts, reads audit logs.
- **User** — manages personal settings, uploads documents, searches, gives feedback, creates issues.

Roles are single-valued (one account holds exactly one of `admin`/`user`). Authorization is enforced
server-side on every protected endpoint.

---

## Access The Product

### Backend API

- **URL:** `http://127.0.0.1:8000` (default; see [installation.md](installation.md)).
- **Requires authentication:** yes, except `/api/health`. Send `Authorization: Bearer <token>`.
- **Supported environment:** local self-hosted.

### Frontend SPA

- **URL:** `http://localhost:5173` (Vite dev) or your static host for the built `dist/`.
- **Requires authentication:** the shell gates protected routes; admin-only nav appears for admins.
- **Notes:** screens are presentational demos; use the API for functional workflows.

### Bootstrap the first admin

There is no public sign-up; accounts are created by an admin. Seed the first admin once, using the
shipped auth service (run from `src/backend`):

```bash
python - <<'PY'
import os
os.environ.setdefault("JWT_SECRET", "please-change-me-to-a-32char-minimum-secret")
from app.core.config import get_settings
from app.persistence import SQLiteDatabase, SQLiteRepository
from auth import AuthenticationService, JWTService
s = get_settings()
repo = SQLiteRepository(SQLiteDatabase(s.database_path))
auth = AuthenticationService(repo, JWTService(s.jwt_secret, s.jwt_expiration_minutes))
auth.create_user("admin-1", "admin@example.com", "change-me", role="admin")
print("admin created")
PY
```

Then obtain a token:

```bash
curl -s -X POST http://127.0.0.1:8000/api/auth/login \
  -H 'Content-Type: application/json' \
  -d '{"email":"admin@example.com","password":"change-me"}'
# -> {"ok":true,"data":{"token":"<JWT>", ...}}
```

---

## Navigation

The SPA side navigation (from `AppShell.tsx`) exposes:

- **Search** — Problem Trace Search chat (all users).
- **Files** — file list + detail (all users).
- **Upload** — upload documents (all users).
- **History** — Chat History analytics (all users).
- **Feedback** — Feedback History / New Issue records (all users).
- **Users** — account administration (**admin only**).
- **Audit** — audit log (**admin only**).
- **SMTP** — mail settings (**admin only**).
- **LLM** — provider/model configuration (**admin only**).
- **Settings** — personal settings (all users).

---

## Core Features (with API)

### Configure the LLM provider (admin)

**What it does:** sets the active provider (OpenAI/Claude/Ollama) and separate generation/embedding
models so LLM-dependent workflows are unblocked.

**Steps:**
1. Put a provider secret in `.env` (e.g. `OPENAI_API_KEY`).
2. `PUT /api/admin/llm/configuration` with provider/model fields.
3. Check `GET /api/llm/blocking-status` → `blocked: false`.

### Manage accounts (admin)

- `GET /api/admin/accounts` (list + stats + filters), `POST /api/admin/accounts` (create),
  `PUT /api/admin/accounts/{id}/role|status`, `POST /api/admin/accounts/{id}/unlock|reset-password`.
  Changes are audit-logged and can trigger SMTP notifications.

### Upload and process a document

- `POST /api/files/upload` — register a document (type from Ticket/Log/Wiki/Meeting Notes/Bug
  Report/Changelog/Issue/Other; Markdown/TXT/PDF/DOCX ≤ 20 MB). Blocked with `409` if no valid LLM
  config.
- `GET /api/files/queue` — see stages (uploading/parsing/indexing/ready) and cancel in-progress.
- `POST /api/files/{id}/process` — decompose content into the 15 RAG fields, index it, and compute
  coverage. `GET /api/files/{id}/coverage` shows covered/missing by category.
- `GET /api/files/list` and `GET /api/files/{id}/detail`; `POST /api/files/{id}/delete` (soft delete,
  30-day recovery) / `/recover`.

### Search and get an answer

- `POST /api/search/consult` — submit a question; returns `clarifying` (with questions),
  `ready_for_retrieval`, or `blocked`.
- `POST /api/search/retrieve` — ranked evidence chunks with source references and similarity.
- `POST /api/search/answer` — structured 15-field answer with confidence band, state, and inline trace.

### Give feedback and create a New Issue

- `POST /api/feedback` — 5-star half-star rating (converted to 10-point) + quick tags + optional
  comment; submission triggers AI self-evaluation across five dimensions.
- `GET /api/feedback/chat-history` — 10-point average, rated/low counts, New Issues created, trends.
- `POST /api/issues` — create a New Issue (15 RAG fields + source query/answer/evidence; document
  type `Issue`). `GET /api/issues` (Feedback History), `GET /api/issues/{id}`,
  `POST /api/issues/{id}/enrich` (index it so it becomes retrievable evidence).

### Retention (admin)

- `GET /api/admin/retention/eligibility` and `POST /api/admin/retention/purge` — enforce the 90-day
  audit retention and purge deleted files (SQLite + vector index) past their 90-day marker.

---

## End-To-End Workflow

1. **Admin:** put a provider secret in `.env`, then `PUT /api/admin/llm/configuration`; confirm
   `GET /api/llm/blocking-status` is unblocked.
2. **User:** `POST /api/files/upload` a support document, then `POST /api/files/{id}/process`.
3. **User:** `POST /api/search/consult` → answer clarifications or skip → `POST /api/search/answer`.
4. **User:** `POST /api/feedback` on the answer; view analytics at `GET /api/feedback/chat-history`.
5. **User:** `POST /api/issues` to capture a New Issue, then `POST /api/issues/{id}/enrich` so it is
   retrievable in future searches.

Expected result: the enriched Issue's fields are returned by `POST /api/search/retrieve` for a
matching query — the knowledge-enrichment loop.

---

## Tips And Best Practices

- Configure the LLM provider first; upload and search are intentionally blocked until then.
- Ratings use a 5-star half-star control and are stored on a 10-point scale for analytics.
- New Issue records use the `Issue` document type only — no severity/status/source fields.

---

## Troubleshooting

### `401` on an API call

- **Likely cause:** missing/expired token.
- **Fix:** log in again via `POST /api/auth/login` and resend the `Authorization: Bearer` header.

### `403` on an admin endpoint

- **Likely cause:** the account is a `user`, not `admin`.
- **Fix:** use an admin token (seed or promote via `PUT /api/admin/accounts/{id}/role`).

### `409 llm_unconfigured_blocked`

- **Likely cause:** no valid LLM configuration.
- **Fix:** configure a provider/model and secret (see [configuration.md](configuration.md)).

---

## Getting Help

- Installation issues: [installation.md](installation.md)
- Configuration questions: [configuration.md](configuration.md)
- Deployment or operations issues: [deployment.md](deployment.md)
- Bugs or feature requests: open an issue at
  https://github.com/NextEvoEco/software-issue-assistant/issues
