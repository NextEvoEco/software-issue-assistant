# Deployment

> **Language:** en
> **Status:** Written from the runnable code in `src/backend` and `src/frontend`. Only deployment
> paths that exist in the repository are documented; container/CI paths are marked not applicable.

---

## Deployment Status

Supported today: **local self-hosted** run — the FastAPI backend via Uvicorn and the React SPA via
Vite (dev server or a static production build). There is **no Dockerfile, container image, or CI
workflow committed yet** (`Not applicable` below), and no reverse-proxy/systemd units are shipped.

---

## Deployment Option: Local self-hosted

### Use When

Running the product on a single OSS self-hosted machine for development, evaluation, or a small
internal deployment.

### Prerequisites

- Python `>=3.12,<3.14`, Node.js (v20+), git.
- Dependencies installed per [installation.md](installation.md).
- `src/backend/.env` with `JWT_SECRET` (32+ chars); optionally an LLM provider secret.

### Build

Frontend production bundle:

```bash
cd src/frontend
npm run build
```

Expected result: `tsc --noEmit && vite build` succeeds and writes static assets to
`src/frontend/dist/` (e.g. `dist/index.html`, `dist/assets/index-*.js`).

The backend needs no build step (interpreted).

### Configure

Set backend configuration in `src/backend/.env` (see [configuration.md](configuration.md)). At
minimum `JWT_SECRET`.

### Start

Backend (production — no reload):

```bash
cd src/backend
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Frontend: serve `src/frontend/dist/` with any static file server (e.g. `npx serve dist`, nginx, or
a CDN). During development use `npm run dev` instead.

Expected result: the API answers on port 8000; the SPA is served from your chosen static host.

### Verify

```bash
curl http://127.0.0.1:8000/api/health
```

Expected result: `{"ok":true,...,"data":{"status":"ok",...}}`.

### Stop Or Roll Back

Stop Uvicorn with Ctrl+C (or your process manager). To roll back, check out the previous git tag/commit
and restart. The SQLite database file (`DATABASE_PATH`) persists across restarts.

---

## Deployment Option: Containers / orchestration

`Not applicable: {no Dockerfile, compose file, or Kubernetes manifests are committed in this
repository yet}`. To containerize, base a backend image on Python 3.12, `pip install -e .`, and run
`uvicorn app.main:app`; serve the built `dist/` from a static image.

---

## Process Management

### backend (uvicorn)

- **Manager:** none shipped — run under your own supervisor (systemd, supervisord, pm2, or a
  container runtime).
- **Start command:** `python -m uvicorn app.main:app --host 0.0.0.0 --port 8000`
- **Restart behavior:** operator-defined.
- **Logs:** Uvicorn writes to stdout/stderr; capture with your process manager.

---

## Health Checks And Monitoring

### API health

- **Command / URL:** `GET http://<host>:8000/api/health`
- **Expected result:** `{"ok":true,"data":{"status":"ok","service":"Software Issue Assistant",...}}`
- **Failure action:** check that `JWT_SECRET` is set and the process is running.

### LLM workflow readiness

- **Command / URL:** `GET http://<host>:8000/api/llm/blocking-status` (authenticated)
- **Expected result:** `blocked: false` when a valid LLM configuration exists.
- **Failure action:** configure a provider/model and secret (see [configuration.md](configuration.md)).

---

## Backup And Recovery

### SQLite database

- **What to back up:** the file at `DATABASE_PATH` (default `src/backend/software_issue_assistant.db`).
- **Backup command:** copy the file while the service is stopped, or use `sqlite3 <db> ".backup ..."`.
- **Restore command:** replace the file and restart the backend.
- **Verification:** `GET /api/health` returns `ok`; existing accounts can log in.

### Vector index

- **What to back up:** only if using persistent ChromaDB; otherwise it is rebuildable by re-indexing
  uploaded documents (enrichment/processing re-creates fragments).

---

## Troubleshooting

### Frontend loads but nothing calls the API

- **Likely cause:** by design — feature screens are presentational and not yet wired to the backend
  (see [user-guide.md](user-guide.md) and per-task evidence).
- **Fix:** exercise functionality through the REST API; UI wiring is a documented follow-up.
- **Verify:** API endpoints respond (see the API groups in the user guide).

### Port already in use

- **Likely cause:** another process holds 8000 (backend) or 5173 (Vite).
- **Fix:** pass `--port` to Uvicorn or set a Vite port; restart.

---

## Deployment Checklist

### Before Deployment

- [ ] `JWT_SECRET` set (32+ chars) and secrets in `.env`, not committed.
- [ ] Backend `pytest` and frontend `npm test` pass.
- [ ] Frontend `npm run build` produces `dist/`.

### After Deployment

- [ ] `/api/health` returns `ok`.
- [ ] An admin has configured an LLM provider so `/api/llm/blocking-status` is unblocked (if using
  upload/search).

---

## Next Steps

- Learn how to use the deployed system: [user-guide.md](user-guide.md)
