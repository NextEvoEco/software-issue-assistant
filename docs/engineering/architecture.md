# Architecture

> **Language:** en
> **Status:** Target architecture (pre-implementation). Derived from the confirmed specification
> chain — CAS (`docs/specs/cas.md`), SDS (`docs/specs/sds.md`), CSS (`docs/specs/css.md`),
> CIS (`docs/specs/cis.md`), SRS (`docs/specs/srs.md`). No source layout exists yet; every
> concrete path below is a **planned** boundary that tasks `t01`–`t22` establish. Items that are
> only decided at code time are marked `Pending implementation`.

---

## System Overview

Software Issue Assistant is a self-hosted, local-first web application that helps FAE, CTS, and
technical support engineers turn uploaded support documents (tickets, logs, wikis, meeting notes,
bug reports, changelogs, issues) into evidence-backed **Problem Trace** answers over 15 fixed RAG
fields. The runtime is a React + TypeScript single-page application talking to a Python 3.12 +
FastAPI REST API. Structured data lives in SQLite; vector retrieval data lives in ChromaDB;
generation and embedding run through an admin-configurable AI provider adapter (OpenAI, Claude,
Ollama); mail runs through a user-configured SMTP adapter. Backend conversation handling is
stateless — the frontend owns conversation context and sends it with each request; the backend
persists only durable domain records (users, files, feedback, New Issue records, audit, LLM
configuration).

---

## Context Diagram

```mermaid
flowchart LR
  Admin["Admin"] --> SPA["React + TS SPA (frontend)"]
  User["User / Support engineer"] --> SPA
  SPA -->|REST + JWT| API["FastAPI REST API (backend)"]
  API --> SQLite[("SQLite<br/>structured data")]
  API --> Chroma[("ChromaDB<br/>vector retrieval")]
  API --> Files[("Local file storage")]
  API -->|admin config + runtime| AI["AI provider adapter<br/>OpenAI / Claude / Ollama"]
  API --> SMTP["SMTP adapter<br/>(user-configured)"]
  Env[".env secrets"] -.->|read, never echoed| API
```

---

## Runtime Components

### Frontend SPA

- **Responsibility:** Route/screen composition, authenticated layout, navigation, theme and
  language (9 locales incl. Arabic RTL) application, conversation-context ownership, API client.
- **Runtime / Technology:** React + TypeScript SPA (no SSR).
- **Location:** `src/frontend/src/` (`app/`, `features/`, `shared/`) — planned, established by `t03`.
- **Notes:** Role-derived UI availability is affordance only; it never substitutes for backend
  authorization (`CAS-MOD-001`).

### Backend API boundary

- **Responsibility:** FastAPI route grouping, request/response binding, authentication binding,
  authorization dispatch, error-envelope shaping.
- **Runtime / Technology:** Python 3.12 + FastAPI.
- **Location:** `src/backend/app/api/` — planned, established by `t01` (`PK-BE-001`).
- **Notes:** No domain workflow internals or direct external calls except through adapters.

### Backend application services

- **Responsibility:** Auth/account, settings, file lifecycle, consultation, answer assembly,
  feedback/enrichment, audit, retention, and admin-only LLM configuration workflows.
- **Runtime / Technology:** Python service layer.
- **Location:** `src/backend/app/services/` and `src/backend/app/domain/` (`PK-BE-002`, `PK-BE-003`).
- **Notes:** Services depend on domain records and adapter contracts, not on UI.

### Adapters & persistence

- **Responsibility:** SQLite persistence, local file storage, ChromaDB retrieval, runtime AI
  provider adapter, LLM admin-configuration adapter (distinct boundary), SMTP adapter, secret-aware
  `.env` access.
- **Runtime / Technology:** Python adapters.
- **Location:** `src/backend/app/adapters/`, `src/backend/app/persistence/` (`PK-BE-004`).
- **Notes:** The runtime AI adapter (`CAS-INT-002`) and the LLM admin-config adapter
  (`CAS-INT-005`) are isolated boundaries that share one underlying provider client.

---

## Module Boundaries

Logical modules follow CAS (`CAS-MOD-001`…`008`) and the CSS package blueprint. Dependency
direction is strictly downward: UI → API/application service → domain workflow →
persistence/retrieval → external adapter.

### Identity, account & audit (`CAS-MOD-004`)

- **Owns:** user records, password verification boundary, JWT session behavior, role checks,
  account status transitions, audit capture, SMTP-triggered notifications.
- **Depends on:** SQLite persistence, SMTP adapter.
- **Location:** `src/backend/app/services/` + `src/backend/app/domain/` — planned.
- **Boundary notes:** Password/secret handling stays inside this boundary or secret-aware adapters.

### File ingestion & evidence (`CAS-MOD-005`)

- **Owns:** upload lifecycle, document-type validation, file metadata, Problem Trace extraction
  orchestration, field coverage, soft-delete/recovery/purge markers.
- **Depends on:** persistence, file storage, vector adapter, runtime AI adapter.
- **Boundary notes:** No search UI state; coordinates indexing through the retrieval adapter.

### Consultation & answer (`CAS-MOD-006`)

- **Owns:** clarification decision, retrieval orchestration, structured answer assembly, confidence
  mapping, inline trace shaping, stateless request handling.
- **Depends on:** vector retrieval adapter, runtime AI adapter, evidence references.
- **Boundary notes:** Accepts conversation context from the frontend; never persists transcripts.

### Feedback & enrichment (`CAS-MOD-007`)

- **Owns:** rating conversion, feedback persistence, AI self-evaluation, Chat History, Feedback
  History, New Issue capture, enrichment-to-evidence handoff.
- **Boundary notes:** The one place where answer/query context becomes a persistent record.

### LLM provider/model configuration (`CAS-MOD-008`)

- **Owns:** admin-only global provider/model config, generation/embedding separation, per-provider
  model lists, `.env` secret read access.
- **Depends on:** authorization (admin role), LLM admin-configuration adapter (`CAS-INT-005`).
- **Boundary notes:** Distinct from identity/account and from the runtime AI adapter; a shared
  blocked/unblocked determination (`CAS-CON-007`) is consumed by file ingestion and consultation.

---

## Data Flow

### Upload → search readiness

```mermaid
sequenceDiagram
  participant U as User (SPA)
  participant API as FastAPI
  participant FS as FileLifecycleService
  participant EX as Extraction/Indexing
  participant CH as ChromaDB
  U->>API: POST upload (file, document_type) + JWT
  API->>FS: register_upload(...)
  FS->>EX: parse + decompose into evidence chunks (15 RAG fields)
  EX->>CH: index vectors (retain source/chunk/field refs)
  EX-->>FS: field coverage + Ready state
  FS-->>API: lifecycle outcome
  API-->>U: queue item Ready (n/15 fields parsed)
```

### Problem-centered consultation

```mermaid
sequenceDiagram
  participant U as User (SPA)
  participant API as FastAPI
  participant CS as ConsultationService
  participant CH as ChromaDB
  participant AI as AI provider adapter
  U->>API: POST search (question + conversation context) + JWT
  API->>CS: run_consultation(...)
  alt context insufficient
    CS-->>U: clarification state (skippable)
  else sufficient
    CS->>CH: retrieve ranked evidence chunks
    CS->>AI: assemble 15-field answer + confidence
    CS-->>API: structured Problem Trace answer + inline trace
    API-->>U: answer card + confidence + trace
  end
```

Before any LLM-dependent flow runs, the centralized determination (`CAS-CON-007`) checks active
provider/model, `.env` secret readability, and latest runtime connection state; when invalid, the
upload and search workflows are blocked as a whole with a clear reason.

---

## Data Model And Storage

### Structured data (SQLite)

- **Stored in:** SQLite via a repository abstraction (`CAS-CON-002`, `CAS-INT-004`).
- **Defined in:** `src/backend/app/persistence/` + `src/backend/app/domain/` — planned, schema
  `Pending implementation` (t02 and feature tasks).
- **Notes:** users, roles, account state, SMTP settings, file metadata, file lifecycle state,
  Problem Trace fragment references, RAG field coverage, answer evidence references, feedback
  ratings, AI self-evaluation dimensions, New Issue field values, active LLM provider/model
  selection, per-provider model list entries, runtime connection state log. No secret plaintext.

### Vector retrieval (ChromaDB)

- **Stored in:** local ChromaDB via a vector adapter.
- **Notes:** evidence-chunk embeddings retaining stable source file / chunk / field references for
  traceability. Collection schema `Pending implementation` (t02/t13).

### File content (local storage)

- **Stored in:** local file storage; metadata in SQLite.
- **Notes:** soft delete with 30-day recovery; deleted content + index purge after 90 days (t14/t21).

### Secrets (`.env`)

- **Stored in:** `.env` / deployment environment, read by secret-aware adapters.
- **Notes:** provider API keys, JWT signing secret, SMTP password. Never returned by API/UI/logs
  (`NFR-LLM-001`, `NFR-SEC-002`); presented only as configured/not-configured.

---

## External Integrations

### AI provider (OpenAI / Claude / Ollama)

- **Used for:** extraction, clarification, answer generation, embeddings, AI self-evaluation.
- **Configuration source:** admin global config (active provider/model) + `.env` secrets.
- **Failure behavior:** runtime failures logged as connection state; LLM-dependent workflows blocked
  as a whole when no valid configuration (`FR-LLM-008`, `BA-LLM-001`).
- **Operational notes:** admin-time config adapter and runtime invocation adapter are separate
  boundaries sharing one provider client; exact model lists `Pending implementation` (t09).

### SMTP (user-configured)

- **Used for:** password reset and account notifications.
- **Configuration source:** admin SMTP settings (host/port/username/password/encryption).
- **Failure behavior:** mail errors logged, never block unrelated operations (`NFR-REL-001`).
- **Operational notes:** plaintext and TLS/SSL supported; credentials masked on read.

---

## Key Decisions

### Boundary-first, layered implementation (`DC-FOUND-001`)

- **Status:** planned (pre-implementation).
- **Evidence:** `docs/specs/cis.md`, `docs/specs/cas.md`.
- **Rationale:** UI / API / domain / persistence / adapter layers exist before file layout so
  modules never read across boundaries.
- **Tradeoffs:** more indirection up front; pays off in testability and traceability.

### Stateless backend conversation (`CAS-CON-004`)

- **Status:** planned.
- **Evidence:** `FR-SEARCH-008`, `CON-DATA-001`.
- **Rationale:** frontend owns conversation context; only feedback/New Issue persist answer context.
- **Tradeoffs:** larger request payloads; keeps backend simple and self-hosting-friendly.

### Multi-provider LLM with secret isolation (`CAS-CON-006`, `CAS-CON-007`)

- **Status:** planned.
- **Evidence:** `CON-LLM-001`, `FR-LLM-001`…`009`.
- **Rationale:** admin-only global config across OpenAI/Claude/Ollama; centralized blocking.
- **Tradeoffs:** adapter complexity; avoids per-user model sprawl and secret leakage.

---

## Constraints And Non-Goals

- Confirmed stack only: React + TS SPA, Python 3.12 + FastAPI, SQLite, ChromaDB, JWT, user SMTP,
  admin-configurable OpenAI/Claude/Ollama (`CON-STACK-001`, `CON-LLM-001`).
- No SSR, no Redis, no mandatory mail SaaS, no unapproved backend runtime (`NFR-PORT-001`).
- Backend authorization is always enforced server-side; frontend visibility is not access control.
- This document describes the **target** architecture; it is not evidence of implemented code.
  Verification against a real repository layout stays `Pending implementation` (`CAS-ASSURE-001`).
