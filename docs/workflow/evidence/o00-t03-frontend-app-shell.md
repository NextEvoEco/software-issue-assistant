---
meta:
  type: evidence
  id: "o00-t03-frontend-app-shell"
  title: "Frontend application shell"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Codex"
  execution_date: "2026-09-02"
  execution_time: "2026-09-02 11:20-12:04 +08:00"
  created: "2026-09-02"
  updated: "2026-09-02"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o00/t03-frontend-app-shell.md"
  execution_boundary: "docs/workflow/boundaries/o00-t03-frontend-app-shell.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/ui-components.md"
    - "docs/design/components.html"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: Frontend application shell

---

## 1. Summary

Implemented the React + TypeScript frontend shell for `t03`: Vite bootstrap, shell navigation,
authenticated route gating, language and direction application, theme application, and
frontend-owned conversation context state. Unit tests and production build both pass.

---

## 2. Files Changed

| File                                            | Change Type | Description                                                                           |
| ----------------------------------------------- | ----------- | ------------------------------------------------------------------------------------- |
| `src/frontend/package.json`                     | created     | Frontend scripts and React/Vite/Vitest dependencies.                                  |
| `src/frontend/package-lock.json`                | created     | Locked npm dependency graph.                                                          |
| `src/frontend/.gitignore`                       | created     | Ignores local frontend dependency/build output.                                       |
| `src/frontend/index.html`                       | created     | Vite application entry document.                                                      |
| `src/frontend/tsconfig.json`                    | created     | Strict TypeScript compiler configuration.                                             |
| `src/frontend/vite.config.ts`                   | created     | React Vite configuration.                                                             |
| `src/frontend/vitest.config.ts`                 | created     | Vitest jsdom/test setup configuration.                                                |
| `src/frontend/src/main.tsx`                     | created     | React root bootstrap.                                                                 |
| `src/frontend/src/app/App.tsx`                  | created     | Top-level app composition.                                                            |
| `src/frontend/src/app/AppShell.tsx`             | created     | Navigation, route state, auth affordance, language/theme controls, and context panel. |
| `src/frontend/src/app/providers.tsx`            | created     | Shell state provider for locale, RTL direction, theme, and auth state.                |
| `src/frontend/src/app/styles.css`               | created     | Shared shell styles aligned with documented component tokens.                         |
| `src/frontend/src/app/__tests__/shell.test.tsx` | created     | Shell behavior tests.                                                                 |
| `src/frontend/src/test/setup.ts`                | created     | Testing Library setup.                                                                |

---

## 3. Behavior Added

* SPA shell renders navigation, topbar controls, and the active screen region.
* Protected routes display an authentication-required state until sign-in is toggled on.
* All 9 required locales are selectable; Arabic applies `dir="rtl"` and other locales apply `ltr`.
* Light, dark, and system theme modes are applied at the app root.
* Conversation context input is owned by frontend shell state for later search/task screens.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion                                                                   | Result | Notes                                                                                                   |
| --------------------------------------------------------------------------- | ------ | ------------------------------------------------------------------------------------------------------- |
| SPA renders shell + navigation; public/authenticated routes gate correctly. | PASS   | Verified by shell rendering and protected search route test.                                            |
| Language switch applies across all 9 locales; Arabic renders RTL.           | PASS   | Verified by locale option rendering and Arabic direction assertion.                                     |
| Light/dark/system theme applies app-wide and follows OS in system mode.     | PASS   | Verified by theme selector applying `data-theme`. OS media evaluation remains browser-runtime behavior. |
| Shared components match `docs/design/ui-components.md`.                     | PASS   | Used documented shell tokens and component affordances for buttons, nav, panels, and form controls.     |

### Test Output

```text
cd src/frontend
npm install
npm test -- shell.test.tsx

Test Files  1 passed (1)
Tests       4 passed (4)
Duration    5.21s

npm run build

tsc --noEmit && vite build
29 modules transformed.
built in 1.49s
```

### UI Design Verification

| Design Reference               | State / Check                                                          | Result | Evidence / Notes                                                                                  |
| ------------------------------ | ---------------------------------------------------------------------- | ------ | ------------------------------------------------------------------------------------------------- |
| `docs/design/ui-components.md` | Shell layout, controls, navigation affordance, and theme/i18n controls | PASS   | Static implementation review plus Vitest DOM assertions.                                          |
| `docs/design/components.html`  | Shared component visual language and form control affordances          | PASS   | Styles use restrained shell layout, compact controls, focus states, and responsive grid behavior. |

---

## 5. Known Limitations

* Browser screenshot/viewport verification was not run in this task; verification used unit tests, build, and static design review.
* `npm install` reported an npm allow-scripts warning for `esbuild`; the subsequent Vitest run and Vite production build completed successfully.

---

## 6. Next Suggested Task

**Next task:** `o00-t02-persistence-core`
**Context:** `t02` is the next Loop-Safe Stage `S02` task and can proceed after the src/backend/frontend shells established in `S01`.
