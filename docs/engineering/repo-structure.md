# Repository Structure

> **Language:** en
> **Status:** documentation tree is real; `src/` tree is planned and `Pending implementation`.

---

## Writing Method

- Describe directories that exist. Mark planned directories explicitly.
- Keep the planned tree identical to `docs/specs/css.md` §2.3; this file does not invent
  structure.
- Update the planned entries to implemented entries as tasks create them.

---

## Top Level

| Path                     | Status                   | Purpose                                                                 |
| ------------------------ | ------------------------ | ----------------------------------------------------------------------- |
| `src/`                   | `Pending implementation` | All application source code. Created by task T01.                       |
| `docs/`                  | exists                   | Specifications, workflow artifacts, design contracts, engineering docs. |
| `.adc/`                  | exists                   | Local AI workflow control: roles, skills, templates, status, memory.    |
| `.agents/`               | exists                   | Local agent skill definitions.                                          |
| `README.md`              | exists                   | Public project description.                                             |
| `AGENTS.md`, `CLAUDE.md` | exists                   | Local agent operating rules.                                            |
| `LICENSE`                | exists                   | License.                                                                |

Build and package manifests (`package.json`, `package-lock.json`, `requirements.txt`,
`vite.config.ts`, `pyproject.toml`) belong at the repository root, outside `src/`. This is the
one exception `docs/specs/css.md` §2.3 grants to the "all source under `src/`" rule.

---

## Planned Source Tree

Reproduced from `docs/specs/css.md` v0.1.2 §2.3. None of these directories exist yet.

```text
src/
  frontend/
    app/        # PK-FE-001 / FL-FE-001 — SPA shell: routing, layouts, providers, theme, language
    features/   # PK-FE-002 / FL-FE-002 — auth, settings, files, search, feedback, admin
    shared/     #                        — shared UI primitives and design tokens
  backend/
    app/
      api/          # PK-BE-001 / FL-BE-001 — FastAPI routes, request/response binding, error envelope
      core/         #                       — configuration, cross-cutting primitives
      domain/       # PK-BE-002 / FL-BE-002 — domain records, lifecycle states, result envelopes
      services/     # PK-BE-003 / FL-BE-003 — application services per capability
      adapters/     # PK-BE-004 / FL-BE-004 — OpenAI, SMTP, ChromaDB, file storage adapters
      persistence/  # PK-BE-004 / FL-BE-004 — SQLite persistence boundary
```

---

## Directory Ownership

| Directory                      | Owns                                                                                                                                   | Must not                                                 |
| ------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------- |
| `src/frontend/app/`            | SPA composition, routing, authenticated and unauthenticated layouts, navigation rail, theme and language application, global providers | Contain feature business behavior                        |
| `src/frontend/features/`       | Screen state, forms, view models, API client usage per capability                                                                      | Touch storage, vector index, SMTP, or the OpenAI API     |
| `src/frontend/shared/`         | Reusable UI primitives aligned to `docs/design/ui-components.md`                                                                       | Hold mutable cross-feature domain state                  |
| `src/backend/app/api/`         | Route grouping, auth dependency binding, authorization dispatch, error envelope                                                        | Contain domain workflow internals                        |
| `src/backend/app/core/`        | Configuration and shared primitives                                                                                                    | Import feature modules                                   |
| `src/backend/app/domain/`      | Domain records, state names, trace references                                                                                          | Import `api`, `services`, `adapters`, or `persistence`   |
| `src/backend/app/services/`    | Application service orchestration                                                                                                      | Import UI concerns or provider-specific clients directly |
| `src/backend/app/adapters/`    | OpenAI, SMTP, ChromaDB, local file storage boundaries                                                                                  | Be bypassed by feature code                              |
| `src/backend/app/persistence/` | SQLite connection, session, repository boundaries                                                                                      | Leak physical schema details to feature modules          |

---

## Test Layout

`Pending implementation`. `docs/engineering/testing.md` records the confirmed tooling
(Vitest + Testing Library, Playwright, pytest + `TestClient`/`httpx`). Frontend tests are
co-located with source; the backend test root is decided by task T01 and recorded here once it
exists.

---

## Documentation Tree

```text
docs/
  design/        # UI contract: screen HTML references and ui-components.md
  engineering/   # this directory — implemented-system engineering docs
  formulation/   # goals, intents, objectives
  reports/       # review reports and test reports
  specs/         # srs, sds, cas, cis, css, sts
  workflow/      # interviews, boundaries, tasks, evidence
```

---

## Creation Provenance

The `src/` tree is first created by
`docs/workflow/tasks/o00/t01-foundation-infrastructure.md` under Execution Task Boundary
`docs/workflow/boundaries/o00-t01-foundation-infrastructure.md`. Tasks T02–T07 add feature
modules inside the same tree without changing its shape.
