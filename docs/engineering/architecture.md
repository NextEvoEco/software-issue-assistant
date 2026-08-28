# Architecture

> **Language:** en
> **Status:** template scaffold, not completed documentation.

---

## Writing Method

- Describe the implemented architecture, not an intended design.
- Source claims from repository structure, runtime entry points, configuration, and tests.
- Keep diagrams synchronized with real module and deployment boundaries.
- Record unknown or undecided areas as `Pending implementation`.
- Avoid tool-specific workflow references.

---

## System Overview

{One paragraph describing what the system does and the high-level runtime shape.}

---

## Context Diagram

```mermaid
flowchart LR
  User["{user or external actor}"] --> System["{system name}"]
  System --> External["{external system or service}"]
```

---

## Runtime Components

### {component-name}

- **Responsibility:** {responsibility}
- **Runtime / Technology:** {runtime-or-framework}
- **Location:** `{path}`
- **Notes:** {important behavior, ownership, lifecycle, or operational detail}

---

## Module Boundaries

> The modules below are the **planned** structure confirmed by `docs/specs/css.md` and
> [o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md); none exist
> as real source yet (`docs/workflow/tasks/o00/t01-foundation-infrastructure.md` is the task
> that will first create them). Record the actual, implemented boundaries here once T01 runs.

### Frontend application shell

- **Owns:** SPA composition, routing, authenticated layout, navigation, theme/language
  application, global providers
- **Depends on:** API client contracts, design assets
- **Location:** `src/frontend/app/` (planned; `Pending implementation`)
- **Boundary notes:** Must not bypass backend authorization (CSS `PK-FE-001`)

### Frontend feature modules

- **Owns:** Screen-specific state, forms, and view models for Auth, Settings, Files, Search,
  Feedback, Admin
- **Depends on:** shared UI primitives, API client abstractions
- **Location:** `src/frontend/features/` (planned; `Pending implementation`)
- **Boundary notes:** Must not directly access storage, vector index, SMTP, or OpenAI API
  (CSS `PK-FE-002`)

### Backend API

- **Owns:** Route grouping, request/response binding, authentication/authorization dispatch,
  error envelope shape
- **Depends on:** identity/authorization services, application service contracts
- **Location:** `src/backend/app/api/` (planned; `Pending implementation`)
- **Boundary notes:** Must not contain domain workflow internals (CSS `PK-BE-001`)

### Backend domain, services, adapters, persistence

- **Owns:** Domain records/state, application service orchestration, external infrastructure
  adapters (SQLite, ChromaDB, OpenAI API, SMTP), persistence access
- **Depends on:** infrastructure boundaries only through adapters
- **Location:** `src/backend/app/{domain,services,adapters,persistence}/` (planned;
  `Pending implementation`)
- **Boundary notes:** Feature services depend on adapters via interfaces, not provider-specific
  details (CSS `PK-BE-002`–`PK-BE-004`)

---

## Data Flow

{Step-by-step description of the main implemented request, job, or user flow.}

```mermaid
sequenceDiagram
  participant A as {actor}
  participant B as {component}
  participant C as {component}
  A->>B: {request}
  B->>C: {operation}
  C-->>B: {result}
  B-->>A: {response}
```

---

## Data Model And Storage

### {entity-name}

- **Stored in:** {database, collection, file, or service}
- **Defined in:** `{path}`
- **Notes:** {fields, lifecycle, ownership, retention, or consistency details}

---

## External Integrations

### {integration-name}

- **Used for:** {purpose}
- **Configuration source:** `{path or env var}`
- **Failure behavior:** {behavior when unavailable, slow, or partially degraded}
- **Operational notes:** {timeouts, retries, rate limits, ownership, or support details}

---

## Key Decisions

### Self-hosted, local-first architecture with adapter-isolated external services

- **Status:** pending
- **Evidence:** `docs/specs/cas.md` (`CAS-ARCH-001`, `CAS-CON-001`, `CAS-CON-002`),
  `docs/formulation/objectives/o01-engineering-baseline.md`
- **Rationale:** Structured data (SQLite) and vector retrieval (ChromaDB) stay local; only the
  OpenAI API and user-configured SMTP are external, both behind explicit adapters. Minimizes
  deployment complexity for OSS self-hosting.
- **Tradeoffs:** No managed database/vector service; operators are responsible for local backup
  and retention.

### Layered dependency direction: UI -> API -> domain -> persistence/retrieval -> adapter

- **Status:** pending
- **Evidence:** `docs/specs/cas.md` (`CAS-ARCH-003`), `docs/specs/css.md`
- **Rationale:** Keeps feature modules from directly coupling to infrastructure details;
  supports independent testing and adapter substitution.
- **Tradeoffs:** More upfront structural discipline than a flat/ad hoc module layout.

### Single `src/` root: `src/frontend/`, `src/backend/`

- **Status:** pending
- **Evidence:** `docs/specs/css.md` (v0.1.2, §2.1, §2.3), explicit user directive
- **Rationale:** Confines all generated source code to one top-level `src/` directory instead
  of parallel top-level `frontend/`/`backend/` directories, keeping the repository root
  reserved for manifests/config (`package.json`, `requirements.txt`, `vite.config.ts`, etc.).
- **Tradeoffs:** Frontend build tooling (Vite) must be configured to treat `src/frontend/` as
  its app root rather than the more conventional `<app-root>/src/`; this is a T01 execution
  concern, not a CSS-level one.

### Toolchain: npm + Vite (frontend), pip + requirements.txt (backend)

- **Status:** pending
- **Evidence:** `docs/formulation/objectives/o01-engineering-baseline.md` §3,
  `docs/workflow/interviews/o01-engineering-baseline.md` Q1–Q2
- **Rationale:** Both tools ship with their respective runtimes (Node.js, Python), minimizing
  install steps for OSS self-hosted operators compared to pnpm/yarn or Poetry/uv.
- **Tradeoffs:** No built-in monorepo workspace tooling from npm alone; no Poetry-style
  dependency resolution guarantees from pip alone. See
  `docs/formulation/objectives/o01-engineering-baseline.md` for the full tradeoff discussion.

---

## Constraints And Non-Goals

- {Implemented architectural constraint or non-goal.}
