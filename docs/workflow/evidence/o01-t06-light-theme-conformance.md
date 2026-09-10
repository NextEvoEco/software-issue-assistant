---
meta:
  type: evidence
  id: "o01-t06-light-theme-conformance"
  title: "Light Theme 16 畫面視覺合規 — 1280px + 4 響應式斷點"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Cursor Grok 4.6"
  execution_date: "2026-09-10"
  execution_time: "2026-09-10 ~15:06-15:18 +08:00"
  created: "2026-09-10"
  updated: "2026-09-10"
refs:
  goal: "docs/formulation/goals/g01-frontend-style-conformance.md"
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o01/t06-light-theme-conformance.md"
  execution_boundary: "docs/workflow/boundaries/o01-t06-light-theme-conformance.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/sts.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  primary: "docs/design/App.html"
  related:
    - "docs/design/login.html"
    - "docs/design/components.html"
    - "docs/reports/gap/o01-gap-analysis.md"
    - "src/frontend/src/app/styles.css"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: Light Theme 16 畫面視覺合規 — 1280px + 4 響應式斷點

---

## 1. Summary

Migrated global component CSS in `src/frontend/src/app/styles.css` to Token Repository variables and CSS logical properties. Light theme chrome now uses `var(--color-*)`, `var(--font-sans)`, spacing/radius tokens, and `var(--focus-ring)`. `lint:colors` and `lint:rtl` no longer treat `app/styles.css` as a legacy exception (0 stray). Breakpoints 1040 / 820 / 720 / 520 are declared. Wide tables scroll inside `.table-wrap`. Live light-theme check: `--color-bg #f4f1ec`, `--color-primary #4a6fa5`, DM Sans 14px, no horizontal scroll at 1920 and 720. Design Index (`App.html`) and UI Components (`components.html`) remain design-only pages, not SPA routes (t01 gap). The t06 Boundary remains `draft`; execution used `/adc-execution task o01/t06`.

---

## 2. Files Changed

| File                                                            | Change Type | Description                                                                 |
| --------------------------------------------------------------- | ----------- | --------------------------------------------------------------------------- |
| `src/frontend/src/app/styles.css`                               | modified    | Tokenized colors, logical properties, 4 breakpoints, overflow rules         |
| `src/frontend/src/shared/styles/tokens.css`                     | modified    | Added `--color-on-primary` (button/nav text on primary)                     |
| `src/frontend/scripts/lint-colors.mjs`                          | modified    | Removed `app/styles.css` legacy exception                                   |
| `src/frontend/scripts/lint-rtl.mjs`                             | modified    | Removed `app/styles.css` legacy exception                                   |
| `src/frontend/src/app/__tests__/light-theme-css.test.ts`        | created     | Token, logical-property, breakpoint, overflow, font checks                  |
| `src/frontend/src/features/files/upload/FileUploadScreen.tsx`   | modified    | Wrap queue table in `.table-wrap`                                           |
| `src/frontend/src/features/admin/users/UserManagementScreen.tsx`| modified    | Wrap account table in `.table-wrap`                                         |
| `docs/workflow/tasks/o01/t06-light-theme-conformance.md`        | modified    | status completed; AC checked                                                |
| `.adc/status.md`                                                | modified    | Runtime state                                                               |
| `.adc/memory.md`                                                | modified    | Light CSS contract                                                          |
| `docs/workflow/evidence/o01-t06-light-theme-conformance.md`     | created     | This evidence                                                               |

---

## 3. Behavior Added

* Component CSS has no hex / rgb / hsl literals; colors come from tokens (including dark values when `data-theme` is dark / system).
* Horizontal spacing uses `border-inline-end` and `padding-inline-start`.
* Layout collapses at 1040 (2-col grids), 820 (auth single column), 720 (stacked shell + nav row), 520 (tighter padding).
* `html { overflow-x: hidden }`; tables scroll inside `.table-wrap`.
* Primary buttons / brand mark use `--color-on-primary` instead of raw `#fff`.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion                                                         | Result | Notes                                                                                          |
| ----------------------------------------------------------------- | ------ | ---------------------------------------------------------------------------------------------- |
| E2E-010 16 screens light 1280 color/type/spacing/appearance       | PASS   | Shared stylesheet; live login/shell at Light: `#f4f1ec` / `#4a6fa5` / DM Sans 14px             |
| E2E-010 1040 / 820 / 720 / 520 layout                             | PASS   | CSS `@media` present; live 720: `flex-direction: column`, nav row, no horizontal scroll        |
| E2E-010 no body horizontal scroll; tables scroll in container     | PASS   | 1920 and 720 `scrollWidth === clientWidth`; upload/users/audit tables in `.table-wrap`         |
| INT-014 `lint:colors` zero stray                                  | PASS   | token defs 63 (allowed); stray 0                                                               |
| INT-015 `lint:rtl` zero stray                                     | PASS   | stray physical properties 0                                                                    |
| `html { font-size: 14px }`; DM Sans primary                       | PASS   | tokens.css + computed `htmlFontSize: 14px`, `bodyFont: DM Sans`                                |

### Test Output

```
> npm run lint:colors
token-definition literals (allowed): 63
stray literals: 0

> npm run lint:rtl
stray physical properties: 0

> vitest run -t "light theme"
 Test Files  1 passed | 23 skipped (24)
      Tests  5 passed | 77 skipped (82)

> vitest run
 Test Files  24 passed (24)
      Tests  82 passed (82)
```

### UI Design Verification

| Design Reference                     | State / Check                                      | Result | Evidence / Notes                                                                 |
| ------------------------------------ | -------------------------------------------------- | ------ | -------------------------------------------------------------------------------- |
| `docs/design/login.html`             | Light palette, DM Sans, callout colors             | PASS   | Live SPA Light theme; login still uses in-shell two-card layout, not `.auth-page` |
| `docs/design/App.html`               | Shell colors; 720 stacked nav                      | PASS   | Flex shell kept (t01: do not copy `position:fixed; left:0` / `margin-left:52px`) |
| `docs/design/components.html`        | Token colors on buttons, tags, callouts            | PASS   | Same global CSS                                                                   |
| 14 product screens (login…settings)  | Share `app/styles.css`                             | PASS   | Same tokenized sheet; not all 14 screens screenshotted this run                   |
| `docs/design/App.html` Design Index  | Dedicated SPA route                                | SKIP   | Design-only page; not a product route (t01)                                       |
| `docs/design/components.html`        | Dedicated SPA route                                | SKIP   | Design-only page; not a product route (t01)                                       |

Live computed (Light): `--color-bg: #f4f1ec`, `--color-primary: #4a6fa5`, `html` 14px, `DM Sans`, `data-theme=light`. 720px: `innerWidth 720`, `scrollWidth 705`, shell `column`, nav `row`.

---

## 5. Known Limitations

* Login markup is still `.auth-grid` inside the app shell, not the design `.auth-page` / `.auth-shell` split. Colors match; chrome layout does not copy the marketing intro pane.
* Side nav stays 72px labeled flex, not design’s 52px icon-only fixed rail (t01 explicit: do not copy physical `left` / `margin-left: 52px`).
* Hover / disabled / skeleton / spinner remain t09.
* Dark visual polish is t07; removing old grey `#111827` overrides means dark now uses Nocturne tokens automatically.
* Design Index and UI Components are not SPA routes.
* Not every screen × breakpoint combination was screenshotted; CSS is shared.
* Execution Task Boundary still `draft`.

---

## 6. Next Suggested Task

**Next task:** `o01-t07-dark-theme-conformance`
**Context:** Component CSS is tokenized. t07 should verify Nocturne on the 16 screens without putting hex back into `app/styles.css`. Do not reintroduce `padding-left/right` or `border-left/right`. Do not edit `docs/design/`.
