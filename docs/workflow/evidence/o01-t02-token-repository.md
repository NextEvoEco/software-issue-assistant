---
meta:
  type: evidence
  id: "o01-t02-token-repository"
  title: "Token Repository Foundation — CSS Custom Property token 系統"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Cursor Grok 4.6"
  execution_date: "2026-09-10"
  execution_time: "2026-09-10 ~14:07-14:21 +08:00"
  created: "2026-09-10"
  updated: "2026-09-10"
refs:
  goal: "docs/formulation/goals/g01-frontend-style-conformance.md"
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o01/t02-token-repository.md"
  execution_boundary: "docs/workflow/boundaries/o01-t02-token-repository.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/sts.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  primary: "docs/reports/gap/o01-gap-analysis.md"
  related:
    - "docs/design/components.html"
    - "docs/design/dark/_dark.css"
    - "src/frontend/src/shared/styles/tokens.css"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: Token Repository Foundation — CSS Custom Property token 系統

---

## 1. Summary

Implemented the o01 Token Repository as a global CSS file at `src/frontend/src/shared/styles/tokens.css`, following the t01 architecture decision. Light tokens match `docs/design/components.html` `:root`; dark and system-dark tokens match `docs/design/dark/_dark.css` (Nocturne). DM Sans is self-hosted as four variable woff2 files (latin + latin-ext, normal + italic) referenced by `@font-face` (no Google Fonts CDN). `main.tsx` imports tokens.css before `app/styles.css`. PR-blocking `lint:colors` and `lint:rtl` scripts pass with documented exceptions: token custom-property definitions, and grandfathered `app/styles.css` until t06/t08. Component CSS was not modified. The t02 Boundary remains `status: draft`; execution proceeded on explicit `/adc-execution task o01/t02`.

---

## 2. Files Changed

| File                                                                | Change Type | Description                                                                |
| ------------------------------------------------------------------- | ----------- | -------------------------------------------------------------------------- |
| `src/frontend/src/shared/styles/tokens.css`                         | created     | Light/dark/system tokens, DM Sans `@font-face`, `html { font-size: 14px }` |
| `src/frontend/src/assets/fonts/DM-Sans-latin-wght-normal.woff2`     | created     | Self-hosted DM Sans variable (latin, normal)                               |
| `src/frontend/src/assets/fonts/DM-Sans-latin-ext-wght-normal.woff2` | created     | Self-hosted DM Sans variable (latin-ext, normal)                           |
| `src/frontend/src/assets/fonts/DM-Sans-latin-wght-italic.woff2`     | created     | Self-hosted DM Sans variable (latin, italic)                               |
| `src/frontend/src/assets/fonts/DM-Sans-latin-ext-wght-italic.woff2` | created     | Self-hosted DM Sans variable (latin-ext, italic)                           |
| `src/frontend/src/main.tsx`                                         | modified    | Import `tokens.css` before `app/styles.css`                                |
| `src/frontend/package.json`                                         | modified    | Added `test:unit`, `lint:colors`, `lint:rtl`                               |
| `src/frontend/scripts/lint-colors.mjs`                              | created     | Hex/rgb/hsl scan with token-def + t06 legacy exceptions                    |
| `src/frontend/scripts/lint-rtl.mjs`                                 | created     | Physical direction scan with t06/t08 legacy exception                      |
| `src/frontend/src/shared/styles/__tests__/tokens.test.ts`           | created     | STS-TC-UNIT-011 / UNIT-012 + font-face + getComputedStyle                  |
| `docs/workflow/tasks/o01/t02-token-repository.md`                   | modified    | status completed; AC checked                                               |
| `.adc/status.md`                                                    | modified    | Runtime state                                                              |
| `.adc/memory.md`                                                    | modified    | Lint exception policy; DM Sans subsets                                     |
| `docs/workflow/evidence/o01-t02-token-repository.md`                | created     | This evidence record                                                       |

`src/frontend/src/app/styles.css` was not modified (t02 out of scope).

---

## 3. Behavior Added

* SPA entry loads a document-level token layer (`:root`, `:root[data-theme="dark"]`, system `@media (prefers-color-scheme: dark)` + `:root:not([data-theme="light"])`).
* `--color-bg` / `--color-primary` (and the other 17 `--color-*` tokens) are readable via `getComputedStyle(document.documentElement)`.
* DM Sans loads from same-origin Vite assets named `DM-Sans-*.woff2`.
* `npm run lint:colors` and `npm run lint:rtl` are the PR-blocking scans for new CSS; they fail on stray hex or physical `left`/`right` outside the documented exceptions.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion                                                                             | Result | Notes                                                                                                        |
| ------------------------------------------------------------------------------------- | ------ | ------------------------------------------------------------------------------------------------------------ |
| `shared/styles/` exists with token CSS                                                | PASS   | `tokens.css`                                                                                                 |
| `:root` 19 `--color-*` match `components.html` (UNIT-011)                             | PASS   | Compared to design file in unit tests                                                                        |
| `:root[data-theme="dark"]` 19 `--color-*`; bg `#161826`, primary `#9184d9` (UNIT-011) | PASS   | Also `--focus-ring` dark override per CAS-FE-INT-001                                                         |
| No `data-theme` + prefers dark → dark; `data-theme="light"` stays light (UNIT-012)    | PASS   | CSS structure + cascade resolver; `getComputedStyle` for light/dark attributes                               |
| DM Sans `@font-face` same-origin, not Google Fonts                                    | PASS   | Four local woff2; scan finds no `fonts.googleapis.com`                                                       |
| `npm run lint:colors` zero stray match (INT-014)                                      | PASS   | 0 stray; 60 allowed token-def literals; 97 grandfathered in `app/styles.css` (t06)                           |
| `npm run lint:rtl` zero stray match (INT-015)                                         | PASS   | 0 stray; 2 grandfathered in `app/styles.css` (t06/t08)                                                       |
| Token CSS imported; `getComputedStyle` returns token values                           | PASS   | `main.tsx` import order; jsdom `getComputedStyle` `#f4f1ec` / `#161826`; Vite served `tokens.css` on `:5173` |

### Test Output

```
> vitest run src/shared/styles/__tests__/tokens.test.ts
 ✓ src/shared/styles/__tests__/tokens.test.ts (9 tests) 67ms
 Test Files  1 passed (1)
      Tests  9 passed (9)

> vitest run -t "token completeness"
 Tests  5 passed | 43 skipped (then +1 getComputedStyle in later run)

> vitest run -t "system mode"
 Tests  3 passed | 45 skipped

> npm run lint:colors
lint:colors scanned CSS under src
token-definition literals (allowed): 60
legacy app/styles.css literals (allowed until t06): 97
stray literals: 0

> npm run lint:rtl
lint:rtl scanned CSS under src
legacy app/styles.css physical properties (allowed until t06/t08): 2
stray physical properties: 0

> npm test
 Test Files  18 passed (18)
      Tests  49 passed (49)

jsdom getComputedStyle:
light default "#f4f1ec"
data-theme=dark "#161826"
data-theme=light "#f4f1ec"

Vite http://127.0.0.1:5173/src/shared/styles/tokens.css
--color-bg: #f4f1ec; no google fonts CDN
```

### UI Design Verification

| Design Reference                | State / Check                                    | Result | Evidence / Notes                                                                                              |
| ------------------------------- | ------------------------------------------------ | ------ | ------------------------------------------------------------------------------------------------------------- |
| `docs/design/components.html`   | `:root` 19 colors + space/radius/font/focus-ring | PASS   | UNIT-011 vs design file                                                                                       |
| `docs/design/dark/_dark.css`    | Nocturne `:root` 19 colors + focus-ring          | PASS   | UNIT-011; `--color-bg: #161826`                                                                               |
| Live SPA chrome                 | Visual 16-screen conformance                     | SKIP   | Out of t02; t06–t09                                                                                           |
| Browser DevTools on running SPA | Interactive theme toggle                         | SKIP   | cursor-ide-browser MCP unavailable this run; values verified via jsdom `getComputedStyle` and Vite-served CSS |

---

## 5. Known Limitations

* `lint:colors` / `lint:rtl` do **not** fail on existing `app/styles.css` hex (97) and physical properties (2). t01 forbade migrating component CSS in t02. t06 must remove the legacy allowlist so the scripts become the raw CAS grep.
* Token-definition hex/rgba in `tokens.css` are STS “合法例外”; a naive `grep -rE "#[0-9a-fA-F]"` over all of `src/` will still match the token file.
* DM Sans (fontsource 5.2.6) ships **latin** and **latin-ext** only. No cyrillic woff2 exists for this family; `ru` continues to rely on the `--font-sans` system fallback (CAS-FE-MOD-004).
* `html { font-size: 14px }` is included per t01 recommendation / Objective §4; it is not a named design token.
* `--focus-ring` is overridden in dark and system-dark (CAS-FE-INT-001), even though the task Notes said non-color tokens stay on `:root` only. CAS wins.
* Execution Task Boundary still `draft`.
* Live Chromium DevTools on the SPA was not available (browser MCP server did not register). Closest substitutes: Vite CSS fetch + jsdom `getComputedStyle`.

---

## 6. Next Suggested Task

**Next task:** `o01-t03-theme-manager` — `initTheme` + `useTheme` + theme toggle
**Context:** Call `initTheme()` as the first statement in `main.tsx` (t01 §9). Do not migrate `app/styles.css` hex. Keep `lint:colors` / `lint:rtl` passing for any new CSS. localStorage key must be `"theme"` with default `"system"`; do not write `data-theme="system"`.
