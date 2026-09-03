# Configuration

> **Language:** en
> **Status:** Verified against `src/backend/app/core/config.py` (typed settings),
> `src/backend/llm/secrets.py` (provider secret reader), and the router/service source. Variable
> names, defaults, and loading behavior are taken from the code, not invented.

---

## Configuration Files

### `src/backend/.env`

- **Used by:** the backend `Settings` (pydantic-settings) and the LLM secret reader.
- **Purpose:** backend runtime configuration and provider/JWT secrets.
- **Required:** yes (at minimum `JWT_SECRET`).
- **Loading:** `Settings` reads `.env` with `env_file=".env"` and `extra="ignore"`
  (`src/backend/app/core/config.py`); the LLM `EnvSecretReader` also reads `.env` for provider keys
  (`src/backend/llm/secrets.py`). Real OS environment variables take precedence over `.env`.
- **Notes:** never commit real secrets; `.env` is developer/operator-local.

---

## Environment Variables

### `JWT_SECRET`

- **Used by:** JWT session issuance/validation (`auth/jwt.py`).
- **Required:** yes.
- **Default:** none — startup fails if unset or shorter than 32 characters.
- **Description:** signing secret for stateless JWT sessions.
- **Example:** `JWT_SECRET=please-change-me-to-a-32char-minimum-secret`

### `JWT_EXPIRATION_MINUTES`

- **Used by:** session expiry.
- **Required:** no.
- **Default:** `60`.
- **Description:** session lifetime in minutes.

### `DATABASE_PATH`

- **Used by:** the SQLite persistence layer.
- **Required:** no.
- **Default:** `software_issue_assistant.db` (relative to the backend working directory).
- **Description:** path to the SQLite database file.

### `ENVIRONMENT`

- **Used by:** health output / operational labeling.
- **Required:** no.
- **Default:** `local`.

### `APP_NAME`

- **Required:** no.
- **Default:** `Software Issue Assistant`.

### `DEBUG_ERROR_ROUTES`

- **Required:** no.
- **Default:** `false`.
- **Description:** enables `/api/debug/error/*` helper routes; keep `false` outside local debugging.

### `OPENAI_API_KEY` / `ANTHROPIC_API_KEY` / `OLLAMA_BASE_URL`

- **Used by:** the LLM provider secret reader (`llm/secrets.py`).
- **Required:** at least one valid provider configuration is needed for LLM-dependent workflows
  (upload processing and search); otherwise those workflows are blocked (see External Services).
- **Description:** provider secrets / base URL. They are **read but never returned** by the API, UI,
  or logs — the API exposes only a masked "configured / not configured" state.
- **Where to get them:** OpenAI / Anthropic dashboards; for Ollama, the local server base URL
  (e.g. `http://localhost:11434`).

---

## External Services

### LLM provider (OpenAI / Claude / Ollama)

- **Used for:** document extraction, clarification, answer generation, embeddings, self-evaluation.
- **Required for:** upload processing and search (LLM-dependent workflows).
- **Setup steps:**
  1. Put the provider secret in `src/backend/.env` (e.g. `OPENAI_API_KEY=...`).
  2. As an **admin**, set the active provider and separate generation/embedding models via
     `PUT /api/admin/llm/configuration`.
  3. Optionally run `POST /api/admin/llm/test-connection` (diagnostic only; not saved as state).
- **Blocking behavior:** with no valid configuration, `GET /api/llm/blocking-status` reports
  `blocked: true`, and upload/search return `409 llm_unconfigured_blocked` (`FR-LLM-008`).
- **Cost / quota notes:** provider-dependent; Ollama is local/free.

### SMTP (mail)

- **Used for:** password reset and account notifications.
- **Required for:** optional (mail features only).
- **Setup steps:**
  1. As an **admin**, configure host/port/username/password/encryption via
     `PUT /api/admin/smtp/settings` (stored in the database, **not** in `.env`).
  2. Test with `POST /api/admin/smtp/test`.
- **Configuration:** stored server-side; the password is masked on read.
- **Notes:** plaintext, STARTTLS, and SSL/TLS are supported; mail failures are logged and never
  block unrelated operations.

---

## Storage And Data Paths

### SQLite (structured data)

- **Stores:** users, accounts, audit events, SMTP settings, file/queue metadata, Problem Trace
  fragments, feedback records, New Issue records, LLM configuration, runtime connection state.
- **Default path:** `software_issue_assistant.db` (backend working directory).
- **Override:** `DATABASE_PATH`.
- **Backup relevance:** yes — this file is the primary datastore.

### ChromaDB (vector retrieval)

- **Stores:** evidence-chunk embeddings with source/chunk/field references.
- **Default:** an **in-memory** backend when `chromadb` is not installed (`app/retrieval/vector_store.py`);
  installing the `vector` extra enables the ChromaDB adapter.
- **Backup relevance:** rebuildable by re-indexing uploaded documents.

### Local file storage

- **Stores:** uploaded document content (target). **Pending implementation:** the current upload flow
  registers file metadata + queue state; processing accepts content explicitly via
  `POST /api/files/{id}/process`. Wiring raw upload bytes to storage is a later integration step.

---

## Example Configuration

### local

```bash
# src/backend/.env
JWT_SECRET=please-change-me-to-a-32char-minimum-secret
JWT_EXPIRATION_MINUTES=60
DATABASE_PATH=software_issue_assistant.db
ENVIRONMENT=local
# Optional: enable an LLM provider so upload/search are not blocked
OPENAI_API_KEY=sk-...
# ANTHROPIC_API_KEY=...
# OLLAMA_BASE_URL=http://localhost:11434
```

---

## Security Notes

- `JWT_SECRET` must be at least 32 characters; use a long random value in any shared environment.
- Provider secrets and SMTP credentials are never returned by the API/UI/logs — only a masked
  configured/not-configured state is exposed.
- Keep `DEBUG_ERROR_ROUTES=false` outside local debugging.
- Conversation transcripts are never persisted; the foundation repository actively rejects
  conversation collections.

---

## Troubleshooting

### Upload or search returns `409 llm_unconfigured_blocked`

- **Likely cause:** no valid LLM configuration (missing provider secret or unset active model).
- **Fix:** set a provider secret in `.env` and configure the provider/model via `/api/admin/llm`.
- **Verify:** `GET /api/llm/blocking-status` returns `blocked: false`.

### SMTP test fails

- **Likely cause:** wrong host/port/encryption or unreachable server.
- **Fix:** correct the settings via `PUT /api/admin/smtp/settings`; the failure is logged and does
  not block other operations.
- **Verify:** `POST /api/admin/smtp/test` returns `delivered: true`.

---

## Next Steps

- Deploy the application: [deployment.md](deployment.md)
- Learn the product workflow: [user-guide.md](user-guide.md)
