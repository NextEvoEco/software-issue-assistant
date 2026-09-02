# Technology Stack

> **Language:** en
> **Status:** Target stack (pre-implementation). The technology **choices** are confirmed by the
> specification chain (`CON-STACK-001`, `CON-LLM-001` in `docs/specs/srs.md`; `CAS-CON-001/002` in
> `docs/specs/cas.md`). No dependency manifests or lockfiles exist yet, so exact version pins are
> `Pending implementation` and are established by `t01` (backend) and `t03` (frontend). Update this
> file with discovered versions once manifests exist.

---

## Languages And Runtimes

### Python

- **Version:** `3.12` (confirmed baseline; exact patch `Pending implementation`)
- **Used for:** backend REST API, application services, domain workflows, adapters.
- **Source:** `src/backend/pyproject.toml` (planned, `t01`).
- **Support notes:** minimum 3.12; no lower runtime approved.

### TypeScript / Node.js

- **Version:** TypeScript `5.x`, Node.js LTS — exact pins `Pending implementation` (`t03`).
- **Used for:** React SPA frontend.
- **Source:** `src/frontend/package.json`, `src/frontend/tsconfig.json` (planned, `t03`).
- **Support notes:** SPA only; no server-side rendering (`CAS-CON-001`).

---

## Frameworks And Libraries

### FastAPI

- **Version:** `Pending implementation` (target: current stable).
- **Type:** runtime.
- **Used for:** backend REST API, routing, request/response models, dependency injection.
- **Source:** `src/backend/pyproject.toml` (planned).
- **Notes:** established in `t01`; hosts the shared error-envelope boundary.

### React

- **Version:** `18.x` target — `Pending implementation`.
- **Type:** runtime.
- **Used for:** SPA UI, feature screens.
- **Source:** `src/frontend/package.json` (planned).
- **Notes:** established in `t03`; consumes design tokens from `docs/design/ui-components.md`.

### Pydantic

- **Version:** `Pending implementation` (ships with FastAPI stack).
- **Type:** runtime.
- **Used for:** request/response validation and typed settings loading from `.env`.
- **Source:** `src/backend/pyproject.toml` (planned).

### passlib / bcrypt

- **Version:** `Pending implementation`.
- **Type:** runtime.
- **Used for:** password hashing/verification (`FR-AUTH-005`, `NFR-SEC-002`).
- **Source:** `src/backend/pyproject.toml` (planned, `t04`).

### PyJWT (or equivalent)

- **Version:** `Pending implementation`.
- **Type:** runtime.
- **Used for:** JWT issuance/validation (`FR-AUTH-003`); no Redis session store.
- **Source:** `src/backend/pyproject.toml` (planned, `t04`).

### AI provider SDKs (OpenAI / Anthropic Claude / Ollama)

- **Version:** `Pending implementation`.
- **Type:** runtime.
- **Used for:** generation and embedding via the AI provider adapter (`CAS-INT-002`, `CAS-INT-005`).
- **Source:** `src/backend/pyproject.toml` (planned, `t09`).
- **Notes:** admin-configurable; the domain layer never hardcodes a provider (`DC-FOUND-002`).

---

## Package And Build Tools

### Python dependency/build tool

- **Version:** `Pending implementation` (pip + `pyproject.toml`, or uv/poetry — chosen in `t01`).
- **Used for:** backend dependency management and packaging.
- **Source:** `src/backend/pyproject.toml`.
- **Notes:** exact tool is a `t01` decision; must produce a lockfile.

### Frontend build tool

- **Version:** `Pending implementation` (Vite target, chosen in `t03`).
- **Used for:** frontend dev server, bundling, TypeScript build.
- **Source:** `src/frontend/package.json`.
- **Notes:** exact tool is a `t03` decision.

---

## Storage And Data Services

### SQLite

- **Version:** bundled with Python runtime.
- **Data stored:** users, roles, account state, SMTP settings, file metadata + lifecycle, Problem
  Trace fragment refs, RAG coverage, feedback records, New Issue records, audit events, LLM
  provider/model selection + model lists, runtime connection state log.
- **Source:** `src/backend/app/persistence/` (planned, schema `Pending implementation`).
- **Notes:** structured store; no secret plaintext; retention markers drive `t21` purge.

### ChromaDB

- **Version:** `Pending implementation`.
- **Data stored:** evidence-chunk embeddings with source/chunk/field references.
- **Source:** `src/backend/app/adapters/` (planned).
- **Notes:** local vector store; collection schema decided in `t02`/`t13`.

### Local file storage

- **Version:** filesystem.
- **Data stored:** uploaded document content (Markdown/TXT/PDF/DOCX ≤ 20 MB).
- **Source:** `src/backend/app/adapters/` (planned).
- **Notes:** soft delete + 30-day recovery; 90-day purge.

---

## External Services

### AI provider (OpenAI / Claude / Ollama)

- **Used for:** extraction, clarification, answer generation, embeddings, self-evaluation.
- **Configuration:** admin global config + `.env` secrets.
- **Notes:** exactly one active provider/model set at a time; blocked-workflow determination when
  no valid config (`FR-LLM-008`).

### SMTP (user-configured)

- **Used for:** password reset, account notifications.
- **Configuration:** admin SMTP settings; secret in `.env` / stored masked.
- **Notes:** plaintext + TLS/SSL; failures logged, non-blocking.

---

## Environment Variables

> Loaded via typed settings at backend startup (`t01`). Names below are the planned contract;
> exact keys are finalized in `t01`/`t04`/`t07`/`t09`.

### `JWT_SECRET`

- **Required:** yes
- **Used by:** auth/session (`t04`)
- **Description:** signing secret for JWT sessions.
- **Example:** `Pending implementation`

### `OPENAI_API_KEY` / `ANTHROPIC_API_KEY` / `OLLAMA_BASE_URL`

- **Required:** at least one valid provider configuration for LLM-dependent workflows.
- **Used by:** AI provider adapter (`t09`)
- **Description:** provider secrets / base URL; read but never echoed.
- **Example:** `Pending implementation`

### `SMTP_PASSWORD` (and host/port/username via settings)

- **Required:** only for mail flows.
- **Used by:** SMTP adapter (`t07`)
- **Description:** SMTP credential; masked on read.
- **Example:** `Pending implementation`

### `DATABASE_URL` / `CHROMA_PATH` / `FILE_STORAGE_PATH`

- **Required:** yes (with sensible local defaults)
- **Used by:** persistence/retrieval/file adapters (`t02`)
- **Description:** local SQLite path, ChromaDB path, file storage root.
- **Example:** `Pending implementation`

---

## Version Support Policy

Confirmed baselines: Python 3.12, React + TypeScript SPA, SQLite, ChromaDB, JWT, user SMTP,
OpenAI/Claude/Ollama. Concrete version pins are established when `t01`/`t03` create the manifests
and must be recorded here at that time. Changing a confirmed baseline requires re-approval per
`CON-STACK-001` / `CON-LLM-001`.

---

## Upgrade Risks

- AI provider SDKs evolve quickly; the adapter boundary (`CAS-INT-002/005`) isolates that churn —
  keep provider specifics out of domain code.
- ChromaDB pre-1.0 API changes may affect the vector adapter; pin and test on upgrade.
- FastAPI/Pydantic major bumps can change validation behavior; covered by backend tests (`t01`+).
