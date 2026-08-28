# Technology Stack

> **Language:** en
> **Status:** template scaffold, not completed documentation.

---

## Writing Method

- List only technologies that exist in source files, dependency manifests, lockfiles, or runtime configuration.
- Include exact versions when they are pinned or discoverable.
- Separate runtime dependencies from development tools.
- Do not include speculative choices.
- Mark missing manifests or undecided versions as `Pending implementation`.

---

## Languages And Runtimes

> The following entries record technology decisions **confirmed** by
> [o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md), not
> technology already present in a manifest — no manifest exists yet. Each entry is marked
> `Pending implementation` until the corresponding manifest/lockfile exists.

### Python

- **Version:** `3.12` (exact patch version: `Pending implementation`)
- **Used for:** Backend runtime (FastAPI application, services, domain, adapters, persistence)
- **Source:** confirmed via `docs/specs/cas.md` (`CAS-ARCH-001`, `CAS-CON-001`) and
  [o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md);
  `Pending implementation` for an actual manifest
- **Support notes:** `Pending implementation`

### Node.js / TypeScript

- **Version:** `Pending implementation` (Node.js LTS; TypeScript version pinned once
  `package.json` exists)
- **Used for:** Frontend runtime (React SPA build and dev server)
- **Source:** confirmed via `docs/specs/cas.md` (`CAS-ARCH-001`, `CAS-CON-001`) and
  [o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md);
  `Pending implementation` for an actual manifest
- **Support notes:** TypeScript `strict` mode is confirmed (see o01); exact compiler version
  `Pending implementation`

---

## Frameworks And Libraries

### React + TypeScript

- **Version:** `Pending implementation`
- **Type:** runtime
- **Used for:** Frontend SPA
- **Source:** confirmed via `docs/specs/cas.md`, `docs/specs/css.md` (`PK-FE-001`,
  `PK-FE-002`); `Pending implementation` for `package.json`
- **Notes:** Confirmed direction, not yet implemented.

### FastAPI

- **Version:** `Pending implementation`
- **Type:** runtime
- **Used for:** Backend REST API
- **Source:** confirmed via `docs/specs/cas.md`, `docs/specs/css.md` (`PK-BE-001`);
  `Pending implementation` for `requirements.txt`
- **Notes:** Confirmed direction, not yet implemented.

---

## Package And Build Tools

### npm

- **Version:** `Pending implementation`
- **Used for:** Frontend package manager
- **Source:** confirmed via
  [o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md) §3 Q1
- **Notes:** Chosen over pnpm/yarn — ships with Node.js, minimizing install steps for
  OSS self-hosted deployment. `Pending implementation` — no `package.json`/`package-lock.json`
  exists yet.

### Vite

- **Version:** `Pending implementation`
- **Used for:** Frontend build tool and dev server
- **Source:** confirmed via
  [o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md) §3 Q1
- **Notes:** `Pending implementation`.

### ESLint + Prettier

- **Version:** `Pending implementation`
- **Used for:** Frontend lint and format
- **Source:** confirmed via
  [o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md) §3 Q1
- **Notes:** `Pending implementation`.

### pip + requirements.txt

- **Version:** `Pending implementation`
- **Used for:** Backend package manager
- **Source:** confirmed via
  [o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md) §3 Q2
- **Notes:** Chosen over Poetry/uv for the same minimal-install-footprint reasoning as npm.
  `Pending implementation` — no `requirements.txt` exists yet.

### ruff

- **Version:** `Pending implementation`
- **Used for:** Backend lint and format
- **Source:** confirmed via
  [o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md) §3 Q2
- **Notes:** `Pending implementation`.

### mypy

- **Version:** `Pending implementation`
- **Used for:** Backend type checking
- **Source:** confirmed via
  [o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md) §3 Q2
- **Notes:** Recommended to be enabled; `Pending implementation`.

---

## Storage And Data Services

### SQLite

- **Version:** `Pending implementation`
- **Data stored:** structured application data (users, accounts, roles, audit records, feedback,
  New Issue records, file metadata, lifecycle state) per `docs/specs/srs.md` `CON-DATA-001`
- **Source:** confirmed via `docs/specs/cas.md` (`CAS-CON-002`); `Pending implementation` for
  an actual database file/connection
- **Notes:** Local-first, self-hosted; no external database server.

### ChromaDB

- **Version:** `Pending implementation`
- **Data stored:** vector retrieval data for Problem Trace evidence chunks
- **Source:** confirmed via `docs/specs/cas.md` (`CAS-CON-002`); `Pending implementation`
- **Notes:** Local-first vector store; no mandatory external vector service.

---

## External Services

### OpenAI API

- **Used for:** Default LLM and embedding provider (extraction, clarification, answer
  generation, self-evaluation)
- **Configuration:** `Pending implementation` (expected: environment variable holding the API
  key, per `CAS-INT-002`)
- **Notes:** Adapter-isolated per CAS; `Pending implementation`.

### User-configured SMTP

- **Used for:** Password reset, account notifications
- **Configuration:** `Pending implementation` (admin-configured via application settings, per
  `CAS-INT-003`)
- **Notes:** Not a mandatory third-party mail SaaS; `Pending implementation`.

---

## Environment Variables

`Pending implementation` — no runtime configuration exists yet. Expected variables (per CAS
adapter contracts) include an OpenAI API key and SMTP connection settings; exact names will be
recorded here once implemented.

---

## Version Support Policy

Dependency versions are pinned **exactly** (frontend `package-lock.json`, backend
`requirements.txt` with explicit version numbers), not as ranges — confirmed via
[o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md) §3 Q4. This
favors reproducibility for OSS self-hosted deployments over automatic minor/patch updates.
`Pending implementation` for the actual pinned versions, which will be recorded here once the
manifests exist.

---

## Upgrade Risks

- `Pending implementation` — no dependencies are implemented yet, so no upgrade risk can be
  assessed. Record real risks here once the manifests and lockfiles exist.
