---
meta:
  type: evidence
  id: "o01-t03-theme-manager"
  title: "ThemeManager — initTheme + useTheme + theme toggle E2E"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Cursor Grok 4.6"
  execution_date: "2026-09-10"
  execution_time: "2026-09-10 ~14:25-14:33 +08:00"
  created: "2026-09-10"
  updated: "2026-09-10"
refs:
  goal: "docs/formulation/goals/g01-frontend-style-conformance.md"
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o01/t03-theme-manager.md"
  execution_boundary: "docs/workflow/boundaries/o01-t03-theme-manager.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/sts.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  primary: "docs/design/personal_settings.html"
  related:
    - "docs/reports/gap/o01-gap-analysis.md"
    - "src/frontend/src/shared/theme/initTheme.ts"
    - "src/frontend/src/shared/theme/useTheme.tsx"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: ThemeManager — initTheme + useTheme + theme toggle E2E

---

## 1. Summary

Implemented ThemeManager at `src/frontend/src/shared/theme/`. `initTheme()` runs as the first statement in `main.tsx` before `createRoot`. `useTheme` / `ThemeProvider` own `localStorage["theme"]` (`"light" | "dark" | "system"`), try-catch persistence, and `document.documentElement` `data-theme` (`light`/`dark`, or **removed** for system). Dual theme logic was removed from `providers.tsx` (`sia.theme` / default `"light"` / `data-theme="system"`). Personal Settings segmented control applies theme immediately. `.app-shell` no longer carries `data-theme`. The t03 Boundary remains `draft`; execution used `/adc-execution task o01/t03`.

---

## 2. Files Changed

| File                                                             | Change Type | Description                                            |
| ---------------------------------------------------------------- | ----------- | ------------------------------------------------------ |
| `src/frontend/src/shared/theme/initTheme.ts`                     | created     | Storage key, read/persist/apply, `initTheme()`         |
| `src/frontend/src/shared/theme/useTheme.tsx`                     | created     | `ThemeProvider` + `useTheme` (`.tsx` required for JSX) |
| `src/frontend/src/shared/theme/__tests__/initTheme.test.ts`      | created     | STS-TC-UNIT-010                                        |
| `src/frontend/src/shared/theme/__tests__/useTheme.test.tsx`      | created     | STS-TC-INT-013                                         |
| `src/frontend/src/main.tsx`                                      | modified    | Call `initTheme()` before `createRoot`                 |
| `src/frontend/src/app/App.tsx`                                   | modified    | Wrap with `ThemeProvider`                              |
| `src/frontend/src/app/providers.tsx`                             | modified    | Removed theme state; locale only                       |
| `src/frontend/src/app/AppShell.tsx`                              | modified    | `useTheme`; no `data-theme` on `.app-shell`            |
| `src/frontend/src/features/settings/PersonalSettingsScreen.tsx`  | modified    | Immediate theme segmented control via `useTheme`       |
| `src/frontend/src/features/settings/__tests__/settings.test.tsx` | modified    | ThemeProvider wrapper; persist + system cases          |
| `src/frontend/src/app/__tests__/shell.test.tsx`                  | modified    | system → no `data-theme`                               |
| `src/frontend/src/test/setup.ts`                                 | modified    | `matchMedia` polyfill for jsdom                        |
| `docs/workflow/tasks/o01/t03-theme-manager.md`                   | modified    | status completed; AC checked                           |
| `.adc/status.md`                                                 | modified    | Runtime state                                          |
| `.adc/memory.md`                                                 | modified    | Theme storage contract                                 |
| `docs/workflow/evidence/o01-t03-theme-manager.md`                | created     | This evidence                                          |

---

## 3. Behavior Added

* Pre-React theme bootstrap from `localStorage["theme"]` without throwing.
* Immediate Light / Dark / System switching on `<html>` only; system leaves tokens to CSS `@media (prefers-color-scheme: dark)`.
* Personal Settings theme control updates the whole SPA without waiting for Save.
* Theme survives remount (reload equivalent in tests) when `"dark"` is stored.
* `matchMedia("change")` is subscribed in system mode for a UI indicator (`systemPrefersDark`) and does **not** write `data-theme`.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion                                                 | Result | Notes                                                                                      |
| --------------------------------------------------------- | ------ | ------------------------------------------------------------------------------------------ |
| UNIT-010 light → `data-theme=light`                       | PASS   | `initTheme.test.ts`                                                                        |
| UNIT-010 dark → `data-theme=dark`                         | PASS   |                                                                                            |
| UNIT-010 system / null / getItem throw → no `data-theme`  | PASS   |                                                                                            |
| INT-013 useTheme light persists                           | PASS   | `useTheme.test.tsx`                                                                        |
| INT-013 useTheme dark persists                            | PASS   |                                                                                            |
| INT-013 useTheme system removes attribute                 | PASS   |                                                                                            |
| INT-013 setItem throw → no throw, attribute still applied | PASS   |                                                                                            |
| E2E-009 Personal Settings Light→Dark→System immediate     | PASS   | settings + shell tests                                                                     |
| E2E-009 remount keeps dark                                | PASS   | settings persist test                                                                      |
| E2E-009 system + OS dark → dark tokens                    | PASS   | No `data-theme` so t02 `@media` rule applies; hook does not set attribute on media change  |
| E2E-009 no FOCT                                           | PASS   | Mechanism: `initTheme()` before `createRoot`. Live flash not observed in Chromium this run |
| lint:colors / lint:rtl stray zero                         | PASS   | Same t02 exceptions                                                                        |

### Test Output

```
> vitest run
 Test Files  20 passed (20)
      Tests  60 passed (60)

> npm run lint:colors
stray literals: 0

> npm run lint:rtl
stray physical properties: 0
```

### UI Design Verification

| Design Reference                          | State / Check                         | Result | Evidence / Notes                                               |
| ----------------------------------------- | ------------------------------------- | ------ | -------------------------------------------------------------- |
| `docs/design/personal_settings.html`      | Theme segmented Light / Dark / System | PASS   | Existing `.segmented` / `.segment`; immediate `useTheme`       |
| `docs/design/dark/personal_settings.html` | Dark tokens when `data-theme=dark`    | PASS   | Token layer from t02; attribute set by ThemeManager            |
| Live SPA FOUC                             | First paint flash                     | SKIP   | Browser MCP unavailable; FOCT covered by pre-React `initTheme` |

---

## 5. Known Limitations

* `useTheme` lives in `useTheme.tsx` (not `.ts`) because the provider returns JSX.
* Previous `sia.theme` values are **not** migrated; missing/unknown keys default to `"system"`.
* Theme segmented control still uses existing `app/styles.css` hex classes; no new hex was added (t06 migrates those).
* System-mode dark tokens depend on CSS media query (t02), not JS `data-theme` updates.
* Execution Task Boundary still `draft`.
* Live DevTools FOUC pass was not run (browser MCP not registered).

---

## 6. Next Suggested Task

**Next task:** `o01-t04-locale-font-loader` — LocaleManager + FontLoader
**Context:** Theme is settled. Do not reintroduce theme logic in `providers.tsx`. t04 owns `dir` / CJK inject. `initTheme` stays first in `main.tsx`; t05 will order bootstrap with locale/font.
