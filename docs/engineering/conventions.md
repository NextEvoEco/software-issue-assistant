# Conventions

> **Language:** en
> **Status:** confirmed decisions recorded; tool configuration files `Pending implementation`.

---

## Writing Method

- Record only conventions that are confirmed by a signed artifact or already enforced by a
  configuration file in the repository.
- Point each convention at the tool that enforces it, or state that enforcement is manual.
- Mark a configuration file that does not exist yet as `Pending implementation`.

---

## Language And Runtime

| Side     | Language   | Runtime     | Source                            |
| -------- | ---------- | ----------- | --------------------------------- |
| Frontend | TypeScript | Node.js LTS | `docs/specs/cas.md` `CAS-CON-001` |
| Backend  | Python     | 3.12        | `docs/specs/cas.md` `CAS-CON-001` |

Python 3.12 is a confirmed architecture constraint, not a preference. Running the backend on a
different minor version is a `CAS-CON-001` violation and requires an approved specification
change.

---

## Frontend Conventions

### Type checking

- TypeScript `strict` mode is on.
- **Source:** [o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md) §3 Q1
- **Config:** `tsconfig.json` — `Pending implementation`
- Type errors are build failures, not warnings.

### Lint and format

- ESLint for lint, Prettier for format. Prettier owns formatting; ESLint rules that conflict with
  Prettier are disabled rather than duplicated.
- **Source:** [o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md) §3 Q1
- **Config:** ESLint flat config and Prettier config — `Pending implementation`

### Module boundaries

Dependency direction is enforced structurally, per `docs/specs/cas.md` `CAS-ARCH-003` and
`docs/specs/css.md`:

- `src/frontend/features/` may import from `src/frontend/shared/`.
- `src/frontend/app/` composes features; features do not import the app shell.
- No frontend module talks to SQLite, ChromaDB, the OpenAI API, or SMTP. All backend access goes
  through the API client contract (`CAS-INT-001`, CSS `PK-FE-002`).
- Frontend role checks are UI affordances only; authorization is enforced by the backend
  (`CAS-CON-003`).

---

## Backend Conventions

### Lint and format

- `ruff` handles both lint and format.
- **Source:** [o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md) §3 Q2
- **Config:** `pyproject.toml` `[tool.ruff]` — `Pending implementation`

### Type checking

- `mypy` is enabled.
- **Source:** [o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md) §3 Q2
- **Config:** `pyproject.toml` `[tool.mypy]` — `Pending implementation`

### Layering

Per `CAS-ARCH-003`, imports flow one way only:

```text
api -> services -> domain
api -> services -> persistence
api -> services -> adapters
```

- `domain` imports nothing from `api`, `services`, `adapters`, or `persistence`.
- `persistence` and `adapters` import nothing from `api` or `services`.
- Only `adapters` and `persistence` may import `sqlite3`, `chromadb`, `openai`, or `smtplib`
  (`CAS-INT-002`, `CAS-INT-003`, `CAS-INT-004`).
- `core` holds cross-cutting configuration and shared primitives and must not import feature
  modules.

### Secrets

- No API key, SMTP credential, or password is hardcoded. Configuration is read through the
  config boundary in `src/backend/app/core/` (`CAS-MOD-004`, `DC-AUTH-002`).
- Secret values are never written to logs, error envelopes, or API responses.

---

## Naming

| Element                                | Convention                                                |
| -------------------------------------- | --------------------------------------------------------- |
| Python modules and packages            | `snake_case`                                              |
| Python classes                         | `PascalCase`                                              |
| Python functions and variables         | `snake_case`                                              |
| TypeScript React components            | `PascalCase`                                              |
| TypeScript functions, variables, hooks | `camelCase` (hooks prefixed `use`)                        |
| Directories                            | lowercase, hyphen-free, matching `docs/specs/css.md` §2.3 |

Structural names defined in `docs/specs/css.md` §3 (`AuthSessionService`,
`FileLifecycleService`, `ConsultationService`, `FeedbackEnrichmentService`,
`authenticate_user`, `register_upload`, `run_consultation`, `submit_feedback`) are preserved
verbatim in source.

---

## Source Location

All source code lives under `src/`. The repository root holds only manifests and tool
configuration (`package.json`, `requirements.txt`, `vite.config.ts`, `pyproject.toml`, and the
like). This is `docs/specs/css.md` v0.1.2 §2.1 and §2.3. See [repo-structure.md](repo-structure.md).

---

## Documentation Language

- `docs/engineering/` is written in English.
- Workflow artifacts under `docs/formulation/`, `docs/workflow/`, and `docs/specs/` follow the
  language already established in each file.
- Code comments explain constraints and intent, not restate the code.

---

## Enforcement Status

`Pending implementation` — no lint, format, or type-check command runs in this repository yet.
Task `docs/workflow/tasks/o00/t01-foundation-infrastructure.md` creates the configuration that
makes these conventions enforceable. Record the actual commands in [testing.md](testing.md) and
this file once they exist.
