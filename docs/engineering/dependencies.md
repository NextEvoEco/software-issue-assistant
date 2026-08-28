# Dependencies

> **Language:** en
> **Status:** confirmed decisions recorded; actual manifests `Pending implementation`.

---

## Writing Method

- Record only dependency decisions that are confirmed by a signed artifact, or dependencies that
  already exist in a manifest or lockfile.
- Keep runtime dependencies separate from development-only tooling.
- Mark any manifest, lockfile, or version that does not exist yet as `Pending implementation`.
- Do not record a planned dependency as an installed dependency.

---

## Version Pinning Strategy

Dependency versions are pinned **exactly**, never as ranges.

- **Decision source:** [o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md)
  §3 Q4, [interview Q4](../workflow/interviews/o01-engineering-baseline.md)
- **Rationale:** OSS self-hosted operators have no centralized dependency-update pipeline.
  Reproducibility of a given checkout is valued over automatic minor/patch uptake.
- **Frontend expression:** exact versions in `package.json`, with `package-lock.json` committed.
- **Backend expression:** `name==X.Y.Z` lines in `requirements.txt`. No `>=`, `~=`, or `^`.
- **Consequence:** upgrades are explicit, reviewed changes to the manifest, not implicit
  resolution results.

---

## Manifests

| Manifest                                | Path                   | Scope                              | Status                   |
| --------------------------------------- | ---------------------- | ---------------------------------- | ------------------------ |
| Frontend dependency manifest            | `package.json`         | React SPA runtime + dev tooling    | `Pending implementation` |
| Frontend lockfile                       | `package-lock.json`    | Resolved frontend dependency graph | `Pending implementation` |
| Backend runtime dependency manifest     | `requirements.txt`     | FastAPI backend runtime            | `Pending implementation` |
| Backend development dependency manifest | `requirements-dev.txt` | Lint, type-check, test tooling     | `Pending implementation` |

Manifests live at the repository root, not under `src/`. `docs/specs/css.md` §2.3 reserves `src/`
for source code and explicitly permits build/package manifests outside it.

---

## Package Managers

### npm (frontend)

- **Decision source:** [o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md) §3 Q1
- **Chosen over:** pnpm, yarn
- **Rationale:** ships with Node.js, so a self-hosting operator needs no extra install step.
- **Installed version:** `Pending implementation`

### pip + requirements.txt (backend)

- **Decision source:** [o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md) §3 Q2
- **Chosen over:** Poetry, uv
- **Rationale:** same minimal-install-footprint reasoning as npm; ships with Python.
- **Installed version:** `Pending implementation`

---

## Runtime Dependencies

> Confirmed by `docs/specs/cas.md` (`CAS-ARCH-001`, `CAS-CON-001`, `CAS-CON-002`,
> `CAS-INT-002`, `CAS-INT-003`) as architecture direction. No manifest exists yet, so every
> pinned version below is `Pending implementation`.

### Frontend

| Dependency           | Purpose                                                          | Pinned version           |
| -------------------- | ---------------------------------------------------------------- | ------------------------ |
| `react`, `react-dom` | SPA rendering runtime                                            | `Pending implementation` |
| Client-side router   | Authenticated/unauthenticated route separation (CSS `PK-FE-001`) | `Pending implementation` |

### Backend

| Dependency  | Purpose                                            | Pinned version           |
| ----------- | -------------------------------------------------- | ------------------------ |
| `fastapi`   | REST API runtime (CSS `PK-BE-001`)                 | `Pending implementation` |
| ASGI server | Local-first application host                       | `Pending implementation` |
| `pydantic`  | Request/response and settings models               | `Pending implementation` |
| `chromadb`  | Vector retrieval adapter backend (CSS `PK-BE-004`) | `Pending implementation` |
| `openai`    | LLM and embedding adapter backend (`CAS-INT-002`)  | `Pending implementation` |

`sqlite3` and `smtplib` are Python standard-library modules and therefore carry no manifest
entry, even though they back the SQLite persistence adapter (`CAS-CON-002`) and the SMTP adapter
(`CAS-INT-003`).

---

## Development Dependencies

| Dependency               | Side     | Purpose                                              | Pinned version           |
| ------------------------ | -------- | ---------------------------------------------------- | ------------------------ |
| `vite`                   | frontend | Build tool and dev server                            | `Pending implementation` |
| `typescript`             | frontend | Type checking in `strict` mode                       | `Pending implementation` |
| `eslint`                 | frontend | Lint                                                 | `Pending implementation` |
| `prettier`               | frontend | Format                                               | `Pending implementation` |
| `vitest`                 | frontend | Unit and integration tests                           | `Pending implementation` |
| `@testing-library/react` | frontend | Component test utilities                             | `Pending implementation` |
| `@playwright/test`       | frontend | End-to-end tests                                     | `Pending implementation` |
| `ruff`                   | backend  | Lint and format                                      | `Pending implementation` |
| `mypy`                   | backend  | Static type checking                                 | `Pending implementation` |
| `pytest`                 | backend  | Unit and integration tests                           | `Pending implementation` |
| `httpx`                  | backend  | Transport for FastAPI `TestClient` integration tests | `Pending implementation` |

Test tooling selections are confirmed by
[o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md) §3 Q3 and map
onto the `STS-TC-UNIT-*` / `STS-TC-INT-*` / `STS-TC-E2E-*` layers in `docs/specs/sts.md`.

---

## Prohibited Dependencies

`docs/specs/cas.md` (`CAS-CON-001`, `DC-FOUND-002`) forbids these without an explicit,
approved architecture change:

- Redis or any other external session/cache server.
- An SSR-first frontend framework in place of the React SPA.
- A mandatory third-party mail SaaS in place of user-configured SMTP.
- Any backend runtime other than Python 3.12 + FastAPI.
- Any managed/hosted database or vector service in place of local SQLite and ChromaDB.

---

## Upgrade Policy

`Pending implementation` — no dependency is installed yet. Once manifests exist, record here how
upgrades are proposed, reviewed, and verified against the test suites in
[testing.md](testing.md).
