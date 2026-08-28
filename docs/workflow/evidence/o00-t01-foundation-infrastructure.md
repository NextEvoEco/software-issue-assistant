---
meta:
  type: evidence
  id: 'o00-t01-foundation-infrastructure'
  title: 'Foundation: Application Shells and Infrastructure Adapters'
  track: 'requirement'
  status: 'completed'
  author: human user
  generate: AI Model
  owner_role: 'quality-engineer'
  executed_by: 'Cursor (Claude Opus 5)'
  execution_date: '2026-08-28'
  execution_time: '11:55-14:15 (UTC+8), approx. 2h20m including two blocker resolutions'
  created: '2026-08-28'
  updated: '2026-08-28'
refs:
  goal: 'docs/formulation/goals/g00-product-goals-roadmap.md'
  objective: 'docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md'
  requirements_baseline: 'srs'
  task: 'docs/workflow/tasks/o00/t01-foundation-infrastructure.md'
  execution_boundary: 'docs/workflow/boundaries/o00-t01-foundation-infrastructure.md'
  specifications:
    - 'docs/specs/srs.md'
    - 'docs/specs/sds.md'
    - 'docs/specs/sts.md'
    - 'docs/specs/cas.md'
    - 'docs/specs/cis.md'
    - 'docs/specs/css.md'
  primary: 'docs/workflow/tasks/o00/t01-foundation-infrastructure.md'
  related:
    - 'docs/workflow/tasks/o00/plan.md'
    - 'docs/formulation/objectives/o01-engineering-baseline.md'
    - 'docs/design/ui-components.md'
    - 'docs/design/components.html'
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: Foundation: Application Shells and Infrastructure Adapters

---

## 1. Summary

T01 created the repository's first source tree under `src/`, split into a React 19 +
TypeScript SPA shell (`src/frontend/`) and a Python 3.12 + FastAPI application
(`src/backend/`), together with the five infrastructure adapter boundaries every later task
depends on: SQLite structured persistence, local file storage, ChromaDB vector retrieval, the
OpenAI API, and user-configured SMTP. Both applications run: the SPA builds and renders an empty
authenticated shell and an empty unauthenticated shell behind a router, and the backend boots
under uvicorn and serves `GET /api/health`, which executes the full
API → service → domain → persistence/adapter path and reports each boundary's state. No feature
behavior from T02-T07 was implemented. Verification is 49 passing backend tests (8 skipped by
design) covering `STS-TC-INT-007` and `STS-TC-INT-008`, plus 17 passing frontend tests, with
ruff, mypy `strict`, ESLint, TypeScript `strict`, and a production Vite build all clean.

Two blockers were found during precondition validation and resolved with explicit user approval
before any source was written; both are recorded in `.adc/status.md` under "Open Blockers".

---

## 2. Files Changed

### Blocker resolution (preceded T01 execution)

| File                                 | Change Type | Description                                                                                           |
| ------------------------------------ | ----------- | ----------------------------------------------------------------------------------------------------- |
| `docs/engineering/dependencies.md`   | created     | Manifests, exact-pin strategy, runtime/dev dependency tables, prohibited dependencies. Closes BLK-01. |
| `docs/engineering/conventions.md`    | created     | Lint, format, type-check, layering, naming, secret handling, source location. Closes BLK-01.          |
| `docs/engineering/repo-structure.md` | created     | Top-level layout, planned `src/` tree from CSS v0.1.2 §2.3, directory ownership table. Closes BLK-01. |
| `docs/engineering/README.md`         | modified    | File index extended with the three new documents.                                                     |

### Root manifests and tool configuration

| File                   | Change Type | Description                                                                                                                                 |
| ---------------------- | ----------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| `package.json`         | created     | Frontend manifest. All dependencies pinned exactly (no ranges). Scripts: `dev`, `build`, `typecheck`, `lint`, `format`, `test`, `test:e2e`. |
| `package-lock.json`    | created     | Resolved frontend dependency graph.                                                                                                         |
| `tsconfig.json`        | created     | TypeScript `strict` plus `noUncheckedIndexedAccess`, `exactOptionalPropertyTypes`, path aliases `@app`/`@shared`/`@features`.               |
| `vite.config.ts`       | created     | Vite root set to `src/frontend`, `/api` dev proxy, Vitest jsdom config.                                                                     |
| `eslint.config.js`     | created     | ESLint flat config, typescript-eslint, react-hooks, Prettier last. Restricts `features/` from importing `@app/*`.                           |
| `.prettierrc.json`     | created     | Format rules.                                                                                                                               |
| `requirements.txt`     | created     | Backend runtime dependencies, exact pins.                                                                                                   |
| `requirements-dev.txt` | created     | pytest, pytest-asyncio, httpx, ruff, mypy, exact pins.                                                                                      |
| `pyproject.toml`       | created     | ruff, mypy `strict`, and pytest configuration.                                                                                              |
| `.env.example`         | created     | Configuration template. No real secret is committed.                                                                                        |
| `.gitignore`           | modified    | Added `var/`, `test-results/`, `playwright-report/`.                                                                                        |

### Frontend source (`src/frontend/`)

| File                                    | Change Type | Description                                                                                  |
| --------------------------------------- | ----------- | -------------------------------------------------------------------------------------------- |
| `index.html`                            | created     | SPA entry document.                                                                          |
| `test-setup.ts`                         | created     | Testing Library setup; stubs `matchMedia` and exposes `setSystemPrefersDark()`.              |
| `app/main.tsx`                          | created     | React root bootstrap.                                                                        |
| `app/App.tsx`                           | created     | Providers plus router composition.                                                           |
| `app/routes.tsx`                        | created     | Routing skeleton that selects the authenticated or unauthenticated layout.                   |
| `app/layouts/AuthenticatedLayout.tsx`   | created     | Navigation rail plus work area.                                                              |
| `app/layouts/UnauthenticatedLayout.tsx` | created     | Centered panel shell.                                                                        |
| `app/layouts/NavigationRail.tsx`        | created     | Rail skeleton with `aria-current` active state and accessible names on icon-only controls.   |
| `app/providers/AppProviders.tsx`        | created     | Session, theme, and language provider composition.                                           |
| `app/providers/ThemeProvider.tsx`       | created     | Applies `data-theme`; tracks the OS preference while set to `system`; persists the choice.   |
| `app/providers/themeContext.ts`         | created     | Theme context and `useTheme`.                                                                |
| `app/providers/LanguageProvider.tsx`    | created     | Applies `lang` and `dir`; persists the locale.                                               |
| `app/providers/languageContext.ts`      | created     | Language context and `useLanguage`.                                                          |
| `app/providers/sessionContext.ts`       | created     | Routing-only session scaffold. T02 owns real authentication.                                 |
| `app/styles/tokens.css`                 | created     | Design tokens copied verbatim from `docs/design/ui-components.md`, plus a dark override set. |
| `app/styles/global.css`                 | created     | Base layout, focus ring, responsive rules, reduced-motion guard.                             |
| `shared/i18n/locales.ts`                | created     | The nine required locales with direction metadata.                                           |
| `shared/theme/theme.ts`                 | created     | Theme vocabulary and `resolveTheme`.                                                         |
| `shared/api/client.ts`                  | created     | The single frontend/backend boundary: base path, bearer token, shared error envelope.        |
| `features/.gitkeep`                     | created     | Placeholder for the T02-T07 feature root.                                                    |

### Backend source (`src/backend/app/`)

| File                                        | Change Type | Description                                                                |
| ------------------------------------------- | ----------- | -------------------------------------------------------------------------- |
| `__init__.py`                               | created     | Package docstring stating the enforced layer order; `__version__`.         |
| `main.py`                                   | created     | `create_app()`; mounts the router at `/api`; registers envelope handlers.  |
| `core/config.py`                            | created     | Pydantic settings. The only place a secret or infrastructure path is read. |
| `domain/results.py`                         | created     | `Outcome[T]` and `OutcomeStatus` covering the nine `CAS-INT-001` states.   |
| `domain/health.py`                          | created     | `HealthState`, `ComponentHealth`, `FoundationHealth`.                      |
| `adapters/contracts.py`                     | created     | `FileStorage`, `VectorIndex`, `AiProvider`, `MailSender` protocols.        |
| `adapters/file_storage.py`                  | created     | Local file storage; rejects keys that escape the storage root.             |
| `adapters/vector_index.py`                  | created     | ChromaDB persistent client, collection-agnostic.                           |
| `adapters/openai_provider.py`               | created     | Configuration-driven OpenAI boundary; no feature call.                     |
| `adapters/smtp_mailer.py`                   | created     | Configuration-driven SMTP boundary; no feature call.                       |
| `persistence/sqlite.py`                     | created     | Transactional connection/session context manager. No feature schema.       |
| `services/foundation_health.py`             | created     | Calls every boundary through its protocol and returns a domain record.     |
| `api/router.py`, `api/routes/foundation.py` | created     | Route grouping and the single scaffold route.                              |
| `api/errors.py`                             | created     | `ErrorEnvelope`, `OutcomeStatus` → HTTP mapping, exception handlers.       |
| `api/dependencies.py`                       | created     | Composition root wiring concrete adapters to service constructors.         |

### Test code

| File                                                   | Change Type | Description                                                            |
| ------------------------------------------------------ | ----------- | ---------------------------------------------------------------------- |
| `src/backend/tests/conftest.py`                        | created     | `tmp_path`-scoped settings, `TestClient` fixture, AI and mail doubles. |
| `src/backend/tests/test_infrastructure_boundaries.py`  | created     | `STS-TC-INT-007`, 11 tests.                                            |
| `src/backend/tests/test_layering.py`                   | created     | `STS-TC-INT-008`, 38 collected (8 skipped by design).                  |
| `src/frontend/app/App.test.tsx`                        | created     | Layout separation, rail accessibility, theme/language application.     |
| `src/frontend/app/providers/ThemeProvider.test.tsx`    | created     | Default, explicit choice, OS tracking, persistence.                    |
| `src/frontend/app/providers/LanguageProvider.test.tsx` | created     | Nine locales, Arabic RTL, LTR return, persistence.                     |
| `src/frontend/shared/api/client.test.ts`               | created     | Base path, bearer token, error envelope, non-JSON fallback.            |

### Engineering documentation

| File                          | Change Type | Description                                                                                          |
| ----------------------------- | ----------- | ---------------------------------------------------------------------------------------------------- |
| `docs/engineering/testing.md` | modified    | Replaced `Pending implementation` with the real suites, locations, and commands now that they exist. |
| `.adc/status.md`              | modified    | Blocker log, task status, resume point.                                                              |

---

## 3. Behavior Added

- The frontend SPA builds and runs. It mounts an empty authenticated shell (navigation rail plus
  work area) or an empty unauthenticated shell (centered panel), and the router picks between
  them.
- Theme application works end to end: `light`, `dark`, and `system`. `system` subscribes to
  `prefers-color-scheme` and re-resolves when the operating system changes, and an explicit
  choice overrides it. The resolved value is written to `data-theme` on the document root and
  persisted across sessions. T04 can attach its theme selector directly to `useTheme()`.
- Language application works end to end across the nine required locales. The selected locale is
  written to `lang`, its direction to `dir`, and Arabic flips the document to RTL. T04 can
  attach its language selector directly to `useLanguage()`.
- The backend starts under uvicorn and serves `GET /api/health`, which runs
  API → service → domain → persistence/adapter and returns each boundary's state.
- SQLite sessions open, commit, and roll back against a database with no feature schema.
- Local file storage writes, reads back, reports existence, and deletes through its own boundary,
  and refuses keys that would escape the storage root.
- The ChromaDB adapter opens a collection-agnostic persistent client on disk.
- The OpenAI and SMTP adapters exist as configuration-driven boundaries and report
  `not_configured` rather than failing when no credential is present.
- Every non-success API response, including framework-generated 404s and request validation
  errors, uses one error envelope shape (`status`, `message`, `details`).

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion                                                                                                                                                           | Result | Notes                                                                                                                                               |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| Frontend SPA builds and renders an empty authenticated shell and an empty unauthenticated shell, with routing distinguishing them                                   | PASS   | `npm run build` succeeds; `App.test.tsx` asserts the rail is present when authenticated and absent when not.                                        |
| Backend FastAPI application starts and exposes at least one scaffold route proving the API/domain/service/adapter/persistence layering compiles and runs end to end | PASS   | uvicorn boot on port 8123 returned HTTP 200 from `GET /api/health`; `test_scaffold_route_executes_the_full_layer_stack` covers it in CI-style runs. |
| SQLite adapter opens a connection/session with no feature schema                                                                                                    | PASS   | `test_sqlite_session_opens_without_any_feature_schema` asserts `sqlite_master` is empty.                                                            |
| Local file storage adapter writes and reads back a file through its own boundary                                                                                    | PASS   | `test_file_storage_writes_and_reads_back_through_its_own_boundary`.                                                                                 |
| ChromaDB adapter opens a collection-agnostic connection                                                                                                             | PASS   | `test_vector_index_opens_a_collection_agnostic_connection`.                                                                                         |
| OpenAI and SMTP adapters exist structurally (config-driven) and are not called by feature code                                                                      | PASS   | `test_ai_and_mail_adapters_exist_and_report_configuration_state`; no feature module exists to call them.                                            |
| No feature module imports SQLite, ChromaDB, OpenAI, or SMTP directly — only the adapters do                                                                         | PASS   | `test_infrastructure_clients_are_confined_to_adapters_and_persistence`, parametrized over every module outside `adapters/` and `persistence/`.      |
| App shell provides a theme/language scaffold: nine locales switchable, `light`/`dark`/`system` applied, Arabic applies RTL to the root element                      | PASS   | 5 theme tests and 4 language tests; `App.test.tsx` asserts `data-theme=dark`, `dir=rtl`, `lang=ar` together.                                        |

### STS Coverage

| Trace ID                                                                   | Implementing file                                     | Result                             |
| -------------------------------------------------------------------------- | ----------------------------------------------------- | ---------------------------------- |
| `STS-TC-INT-007` (self-hosted, local-first infrastructure boundary)        | `src/backend/tests/test_infrastructure_boundaries.py` | PASS (11 tests)                    |
| `STS-TC-INT-008` (layered architecture and API/data foundational boundary) | `src/backend/tests/test_layering.py`                  | PASS (30 run, 8 skipped by design) |

The 8 skips are intentional: the "infrastructure clients are confined" check is parametrized over
every module, and modules inside `adapters/` and `persistence/` are the layers that legitimately
own those clients, so they skip rather than assert a false negative.

### Test Output

```
$ .venv/Scripts/python -m pytest
platform win32 -- Python 3.12.10, pytest-9.1.1, pluggy-1.6.0
rootdir: D:\Develop\workspace\software-issue-assistant
configfile: pyproject.toml
testpaths: src/backend/tests
collected 57 items

src\backend\tests\test_infrastructure_boundaries.py ...........          [ 19%]
src\backend\tests\test_layering.py .....................ssssss.......... [ 84%]
.ss......                                                                [100%]

SKIPPED [8] src\backend\tests\test_layering.py:79: adapters and persistence own the infrastructure clients
49 passed, 8 skipped in 1.46s
```

```
$ npm test
 RUN  v4.1.11 D:/Develop/workspace/software-issue-assistant/src/frontend

 Test Files  4 passed (4)
      Tests  17 passed (17)
   Duration  1.45s
```

```
$ .venv/Scripts/python -m ruff check src
All checks passed!

$ .venv/Scripts/python -m mypy
Success: no issues found in 23 source files

$ npm run typecheck
> tsc --noEmit
(no output)

$ npm run lint
> eslint .
(no output)

$ npm run build
> tsc --noEmit && vite build
vite v8.2.2 building client environment for production...
36 modules transformed.
dist/index.html                   0.43 kB | gzip:  0.29 kB
dist/assets/index-DsX5OGIG.css    2.85 kB | gzip:  1.11 kB
dist/assets/index-DjSKQXlq.js   233.40 kB | gzip: 74.87 kB
built in 1.38s
```

```
$ uvicorn app.main:app --app-dir src/backend --host 127.0.0.1 --port 8123
$ curl http://127.0.0.1:8123/api/health
STATUS=200
{"application":"Software Issue Assistant","version":"0.1.0","ready":true,"components":[
 {"name":"structured_storage","state":"ready","detail":"var\\software-issue-assistant.sqlite3"},
 {"name":"file_storage","state":"ready","detail":"var\\files"},
 {"name":"vector_index","state":"ready","detail":"var\\chroma"},
 {"name":"ai_provider","state":"not_configured","detail":"SIA_OPENAI_API_KEY is not set"},
 {"name":"mail_sender","state":"not_configured","detail":"SIA_SMTP_HOST is not set"}]}
```

### UI Design Verification

T01 produces no product screen, so only shell-level and shared-token requirements apply.

| Design Reference                                              | State / Check                                                                                      | Result | Evidence / Notes                                                                                                                                                                                                         |
| ------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `docs/design/ui-components.md` §CSS 變數                      | Token names reproduced verbatim                                                                    | PASS   | `src/frontend/app/styles/tokens.css` uses the identical variable names, values, font stack, spacing scale, radii, and focus ring.                                                                                        |
| `docs/design/ui-components.md` §間距與尺寸                    | Rail 52px desktop / 48px mobile, main padding `24px 22px 32px` → `12px`, control 44px, button 40px | PASS   | Encoded as tokens and applied in `global.css`; the mobile values are behind the `<= 720px` breakpoint.                                                                                                                   |
| `docs/design/ui-components.md` §響應式規則                    | `<= 720px` reduces main padding and narrows the rail                                               | PASS   | Media query present. Multi-column grid collapse is not applicable: no grid screen exists yet.                                                                                                                            |
| `docs/design/ui-components.md` §WCAG 2.1 AA                   | Visible focus state; icon-only controls carry an accessible name; reduced motion respected         | PASS   | `:focus-visible` uses `--focus-ring`; `test_gives_every_icon_only_rail_control_an_accessible_name` asserts every rail link has an accessible name; `prefers-reduced-motion` guard present.                               |
| `docs/design/ui-components.md` §互動模式 (navigation)         | Current page uses primary fill and `aria-current="page"`                                           | PASS   | `NavLink` sets `aria-current`; `.nav-rail__item[aria-current='page']` applies the primary fill.                                                                                                                          |
| `docs/design/ui-components.md` §互動模式 (language, theme)    | Nine locales including Arabic RTL; light/dark/system with OS tracking                              | PASS   | Covered by the provider suites.                                                                                                                                                                                          |
| `docs/design/components.html`                                 | Shared component catalog                                                                           | SKIP   | Deliberate. Button, input, modal, toast, table, badge, and the rest are shared components whose visual states belong to the tasks that first render them (T02-T07). T01 supplies only the token layer they will consume. |
| Screen files (`login.html`, `file_upload.html`, and the rest) | Screen implementation                                                                              | SKIP   | Out of T01 scope by the task's own Boundary; assigned to T02-T07.                                                                                                                                                        |

No deviation from the design contract was introduced.

---

## 5. Known Limitations

- **Playwright is installed but has no config or specs.** T01 produces no user workflow to drive,
  so the first end-to-end spec belongs to T02 (`STS-TC-E2E-001`). Browser binaries have not been
  downloaded (`npx playwright install` has not been run).
- **`docs/engineering/stack.md` and `architecture.md` still carry `Pending implementation` and
  `pending` markers** for versions and decision status. Their content is now verifiable from the
  manifests T01 created. Refreshing them was left out because the T01 Execution Task Boundary
  covers source, test, config, and evidence — not the wider engineering documentation set.
  `testing.md` was updated because the loop needs a real test command to proceed.
- **TypeScript is pinned to 6.0.3, not the latest 7.0.2.** typescript-eslint 8.68.0 declares a
  peer range of `>=4.8.4 <6.1.0`, so TypeScript 7 could not be installed alongside the
  ESLint tooling confirmed in o01. 6.0.3 is the newest version satisfying both.
- **The session context is a routing scaffold only.** `SessionContext` defaults to
  `authenticated: false` and has no way to change at runtime; T02 replaces it with real session
  handling. It is not, and must not be treated as, an authorization mechanism.
- **`var/` was created during the uvicorn boot check** and is gitignored. It holds an empty
  SQLite file and empty ChromaDB and file-storage directories; deleting it is safe.
- **The frontend has no state management library, no i18n message catalog, and no shared
  component library yet.** Only the token layer, the provider scaffolds, and the API client
  boundary exist, which is exactly the task scope.

---

## 6. Next Suggested Task

**Next task:** `T02 authentication-access-control` — Authentication, session, and access control
(`docs/workflow/tasks/o00/t02-authentication-access-control.md`).

**Context the next executor should know:**

- Run backend commands through `.venv/Scripts/python` (Python 3.12.10). Python 3.13.11 is also on
  this machine and must not be used for the backend — `CAS-CON-001` pins 3.12.
- `SessionContext` in `src/frontend/app/providers/sessionContext.ts` is a placeholder. Replace it
  rather than building on top of it, and keep the rule that frontend route protection is a UX
  affordance while the backend enforces authorization.
- Add auth routes under `src/backend/app/api/routes/` and register them in
  `src/backend/app/api/router.py`. The `/api` prefix is applied once, in `create_app()`.
- Return `Outcome` from services and let `app/api/errors.py` map it to HTTP. Do not raise HTTP
  exceptions from a service.
- `src/backend/tests/test_layering.py` will fail the build if a new module violates the layer
  direction or imports an infrastructure client outside `adapters/` and `persistence/`. Treat a
  failure there as a design signal, not a test to relax.
- The `ALLOWED_LAYER_IMPORTS` table in that file is the machine-readable form of
  `CAS-ARCH-003`; extend it only if a specification change authorizes it.
- T02 needs the first Playwright config; `@playwright/test` 1.62.1 is already pinned in
  `package.json`.
