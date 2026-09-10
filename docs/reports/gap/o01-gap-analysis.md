---
meta:
  type: gap-report
  id: "o01-gap-analysis"
  title: "Frontend Gap Analysis — src/frontend/src vs docs/design"
  track: "technical"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "software-engineer"
  created: "2026-09-10"
  updated: "2026-09-10"
refs:
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  task: "docs/workflow/tasks/o01/t01-gap-analysis.md"
  execution_boundary: "docs/workflow/boundaries/o01-t01-gap-analysis.md"
  primary: "docs/design/components.html"
  related:
    - "docs/design/dark/_dark.css"
    - "src/frontend/src/app/styles.css"
    - "src/frontend/src/app/providers.tsx"
    - "src/frontend/src/main.tsx"
    - "docs/specs/cas.md"
    - "docs/specs/css.md"
---

# Gap Analysis: `src/frontend/src/` ↔ `docs/design/`

> Read-only analysis for o01-t01. No source files were modified.
> Actual frontend root is `src/frontend/src/` (not `frontend/src/`). Specs and grep recipes that say `frontend/src/` must be executed against `src/frontend/src/`.

---

## 1. Current CSS Architecture

| Question            | Finding                                                                                                                     |
| ------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| CSS Modules         | **None.** No `*.module.css` files.                                                                                          |
| Tailwind            | **None.** Not in `src/frontend/package.json`. `postcss` is a Vite transitive dependency only.                               |
| Global stylesheet   | **Yes.** Single file `src/frontend/src/app/styles.css` (667 lines), imported from `src/frontend/src/main.tsx`.              |
| Other style sources | One inline style in `ChatHistoryScreen.tsx` (`width` percentage only; no color). Components use global `className` strings. |
| Vite CSS pipeline   | Default Vite + `@vitejs/plugin-react`. No extra CSS preprocessor config.                                                    |

**Directory (style-relevant):**

```text
src/frontend/
  index.html                  # no theme script, no font link, no CSP meta
  package.json                # react 18.3, vite 7, typescript 5.9, vitest
  vite.config.ts              # react plugin only
  src/
    main.tsx                  # imports ./app/styles.css then createRoot
    app/
      styles.css              # THE only CSS
      providers.tsx           # locale + theme React state
      App.tsx / AppShell.tsx
    features/                 # screens; no per-feature CSS
    shared/
      rag-fields/             # coverage UI only
      __tests__/
      styles/                 # MISSING (FL-FE-STYLE-001)
      theme/                  # MISSING (FL-FE-STYLE-002)
      locale/                 # MISSING (FL-FE-STYLE-003)
      fonts/                  # MISSING (FL-FE-STYLE-004)
```

**Verdict:** the live app is a **single global stylesheet**. There is no token layer, no CSS Modules, and no utility framework.

---

## 2. Token Usage

**CSS Custom Properties in `src/frontend/src/`:** none. No `--color-*`, `--space-*`, `--radius-*`, `--font-sans`, or `--focus-ring`.

Light token contract (`docs/design/components.html` `:root`) — all missing in implementation:

| Token                     | Light contract                    | Present in frontend?                              |
| ------------------------- | --------------------------------- | ------------------------------------------------- |
| `--color-bg`              | `#f4f1ec`                         | no (hardcoded `#f4f1ec`)                          |
| `--color-nav`             | `#eeebe3`                         | no (hardcoded)                                    |
| `--color-surface`         | `#fffefa`                         | no (hardcoded)                                    |
| `--color-card`            | `#fff`                            | no (hardcoded `#fff`)                             |
| `--color-border`          | `#e2dbd1`                         | no (hardcoded)                                    |
| `--color-border-strong`   | `#dbd4c8`                         | no (hardcoded)                                    |
| `--color-text`            | `#111827`                         | no (hardcoded)                                    |
| `--color-heading`         | `#0f172a`                         | **unused** (headings inherit `#111827`)           |
| `--color-muted`           | `#5f5b55`                         | no (hardcoded)                                    |
| `--color-muted-2`         | `#a09a91`                         | no (hardcoded)                                    |
| `--color-primary`         | `#4a6fa5`                         | no (hardcoded)                                    |
| `--color-primary-strong`  | `#315f9f`                         | no (hardcoded)                                    |
| `--color-primary-soft`    | `#eaf2ff`                         | no (hardcoded)                                    |
| `--color-success`         | `#15803d`                         | no (hardcoded)                                    |
| `--color-success-soft`    | `#ecfdf3`                         | no (hardcoded)                                    |
| `--color-danger`          | `#b91c1c`                         | no (hardcoded)                                    |
| `--color-danger-soft`     | `#fff1f1`                         | no (hardcoded)                                    |
| `--color-warning`         | `#92400e`                         | no (hardcoded)                                    |
| `--color-warning-soft`    | `#fdf9ee`                         | no (hardcoded)                                    |
| `--space-1` … `--space-8` | 4 / 8 / 12 / 16 / 20 / 24 / 32 px | no (raw px)                                       |
| `--radius-sm/md/lg`       | 6 / 8 / 12 px                     | no (`8px` used widely; `--radius-lg` 12px unused) |
| `--font-sans`             | DM Sans + Noto CJK stack          | no (shortened stack, see §5)                      |
| `--focus-ring`            | `0 0 0 3px rgba(74,111,165,.28)`  | **absent**                                        |

Dark token contract (`docs/design/dark/_dark.css` `:root`, Nocturne DS) is **not implemented**. Frontend dark mode only overrides two properties with non-Nocturne greys:

| Property   | Frontend dark   | Nocturne contract          |
| ---------- | --------------- | -------------------------- |
| background | `#111827`       | `--color-bg: #161826`      |
| color      | `#f9fafb`       | `--color-text: #e9e9ed`    |
| primary    | still `#4a6fa5` | `--color-primary: #9184d9` |

`:root[data-theme="dark"]` in frontend does not redefine a token set, so almost every component hex stays light-themed even when `data-theme="dark"` is set.

---

## 3. Hardcoded Color Estimate

Scan (equivalent to CAS-FE-ASSURE-001, path corrected to `src/frontend/src/`):

| Pattern             | File                              | Count  |
| ------------------- | --------------------------------- | ------ |
| `#[0-9a-fA-F]{3,8}` | `src/frontend/src/app/styles.css` | **97** |
| `rgba?(` / `hsla?(` | CSS                               | **0**  |
| Unique hex literals | `styles.css`                      | **29** |

Unique values and nearest design token (or “not in catalogue”):

| Hex       | Occurrences (approx.) | Maps to                                              |
| --------- | --------------------- | ---------------------------------------------------- |
| `#f4f1ec` | 6                     | `--color-bg`                                         |
| `#111827` | 8                     | `--color-text` (also **misused** as dark background) |
| `#f9fafb` | 1                     | **not in catalogue** (frontend-only dark text)       |
| `#eeebe3` | 1                     | `--color-nav`                                        |
| `#fffefa` | 8                     | `--color-surface`                                    |
| `#fff`    | 8                     | `--color-card` (also used as on-primary text)        |
| `#e2dbd1` | 8                     | `--color-border`                                     |
| `#dbd4c8` | 1                     | `--color-border-strong`                              |
| `#e1d9cf` | 1                     | not a `:root` token (design workspace border)        |
| `#e5ded4` | 3                     | not a `:root` token (design divider)                 |
| `#5f5b55` | 12                    | `--color-muted`                                      |
| `#a09a91` | 1                     | `--color-muted-2`                                    |
| `#4a6fa5` | 7                     | `--color-primary`                                    |
| `#315f9f` | 4                     | `--color-primary-strong`                             |
| `#eaf2ff` | 2                     | `--color-primary-soft`                               |
| `#cddcf0` | 3                     | not a `:root` token (design callout/tag border)      |
| `#f4f8fd` | 1                     | not a `:root` token (design info callout fill)       |
| `#15803d` | 3                     | `--color-success`                                    |
| `#ecfdf3` | 3                     | `--color-success-soft`                               |
| `#bbf7d0` | 3                     | not a `:root` token                                  |
| `#b91c1c` | 5                     | `--color-danger`                                     |
| `#fff1f1` | 5                     | `--color-danger-soft`                                |
| `#fecaca` | 3                     | not a `:root` token                                  |
| `#92400e` | 2                     | `--color-warning`                                    |
| `#fdf9ee` | 2                     | `--color-warning-soft`                               |
| `#fde68a` | 1                     | not a `:root` token                                  |
| `#4b5563` | 2                     | not a `:root` token (design `.tag` text)             |
| `#ded7cd` | 1                     | not a `:root` token (design input border)            |
| `#c9bfb1` | 1                     | not a `:root` token (design dropzone)                |

**t02 grep implication:** Token Repository **must** contain hex (and `--focus-ring` contains `rgba()`). STS-TC-INT-014 allows “合法例外”. t02’s PR-blocking scanner must treat `src/frontend/src/shared/styles/**` custom-property **definitions** as the authorized exception; component CSS remains zero-hex. Do not run the raw CAS one-liner against the token file without that exclusion, or t02 will fail its own scan.

Component color migration (`var(--color-*)` in `app/styles.css`) is **out of t02** (belongs to t06–t09). After t02, the 97 hex matches in `app/styles.css` will remain until those tasks.

---

## 4. Physical Direction Properties

CAS-FE-CON-002 pattern `padding-|margin-|border-(left|right)` in `src/frontend/src/`:

| File                              | Line | Declaration                        |
| --------------------------------- | ---- | ---------------------------------- |
| `src/frontend/src/app/styles.css` | 41   | `border-right: 1px solid #dbd4c8;` |
| `src/frontend/src/app/styles.css` | 563  | `padding-left: 18px;` (`.plain`)   |

**Count: 2** (must become `border-inline-end` and `padding-inline-start` in t06/t08).

Related but **outside** the CAS padding/margin/border grep (still RTL-relevant; STS-TC-INT-015 also scans `left:` / `right:`):

| Declaration                                                 | Notes                                                                      |
| ----------------------------------------------------------- | -------------------------------------------------------------------------- |
| `text-align: left` (table, language-option, locked-details) | Use `start` or inherit `dir`                                               |
| `text-align: right` on `.language-option[dir="rtl"]`        | Per-element RTL hack; document `dir` + logical alignment should replace it |

No `margin-left/right` or `padding-right` today. Design HTML uses `position: fixed; left: 0` and `margin-left: 52px` on the shell; frontend shell is flex (not fixed), so those physical `left` values are not copied yet — t06 must not copy them as-is.

---

## 5. DM Sans / Font Loading

| Check                       | Result                                                             |
| --------------------------- | ------------------------------------------------------------------ |
| `@font-face`                | **Absent**                                                         |
| woff/woff2/ttf/otf in repo  | **None**                                                           |
| Google Fonts / CDN `<link>` | **None** in `index.html` or JS                                     |
| `font-family`               | `"DM Sans", "Noto Sans TC", system-ui, sans-serif` on `:root` only |
| CJK runtime loader          | **Absent**                                                         |
| `html { font-size: 14px }`  | **Absent** (browser default 16px)                                  |

DM Sans is a **name in the stack only**. The browser falls through to `system-ui`. This is **not** a CDN load and **not** a Vite bundle. t02 must add a same-origin woff2 + `@font-face` (`CAS-FE-CON-005`). t04 adds Noto Sans CJK CDN inject.

Current stack omits Noto Sans SC/JP/KR and the design system fallbacks (`-apple-system`, `BlinkMacSystemFont`, `Segoe UI`). `--font-sans` in t02 must copy the design contract stack verbatim.

---

## 6. ThemeManager / LocaleManager / FontLoader Status

| Module (CSS / CAS)                                          | Status                 | Current stand-in                                         |
| ----------------------------------------------------------- | ---------------------- | -------------------------------------------------------- |
| Token Repository (`CAS-FE-MOD-001`, `FL-FE-STYLE-001`)      | **Absent**             | hex in `app/styles.css`                                  |
| ThemeManager (`CL-STYLE-001`, `FN-STYLE-001`)               | **Absent** as a module | `AppProviders` in `src/frontend/src/app/providers.tsx`   |
| `initTheme`                                                 | **Absent**             | theme applied in `useEffect` **after** React mount       |
| `useTheme`                                                  | **Absent**             | `useAppSettings().theme`                                 |
| LocaleManager (`CL-STYLE-002`)                              | **Absent** as a module | `useEffect` sets `document.documentElement.dir` / `lang` |
| FontLoader / `loadCJKFont` (`CL-STYLE-003`, `FN-STYLE-002`) | **Absent**             | —                                                        |

### Theme behavior vs contract (inputs for t03)

| Contract (`CAS-FE-CON-003/004/006`, `CAS-FE-INT-002`)                                                        | Current                                                          |
| ------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------- |
| localStorage key `"theme"`                                                                                   | `"sia.theme"`                                                    |
| default missing/invalid → `"system"`                                                                         | default `"light"`                                                |
| try-catch around storage                                                                                     | **none** (throws if storage blocked)                             |
| sync read before `createRoot`                                                                                | **useEffect** (FOUC / fails CAS-FE-INT-002)                      |
| `data-theme` only on `<html>`                                                                                | also `data-theme={theme}` on `.app-shell` (`AppShell.tsx`)       |
| system = attribute **absent**; CSS `@media (prefers-color-scheme: dark)` + `:root:not([data-theme="light"])` | writes `data-theme="system"`; **no** `prefers-color-scheme` rule |
| dark tokens via `:root[data-theme="dark"]`                                                                   | only bg/color greys; components stay light hex                   |

### Locale behavior vs contract (inputs for t04)

| Contract                                                                      | Current                                                                               |
| ----------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| locale ids `en` / `zh-tw` / `zh-cn` / `ja` / `ko` / `ar` / `es` / `fr` / `ru` | `en-US`, `zh-TW`, `zh-CN`, `ja-JP`, `ko-KR`, `fr-FR`, `es-ES`, `ru`, `ar`             |
| localStorage key for locale                                                   | `"sia.locale"` (not specified by o01 theme contract; t04 should not assume `"theme"`) |
| static map `{ dir, needsCJK }`                                                | inline `locale === "ar" ? "rtl" : "ltr"` only                                         |
| notify FontLoader                                                             | no                                                                                    |

---

## 7. Other Structural Gaps (for t06–t09, not t02)

Recorded so later tasks do not rediscover them. Not a t01 architecture fork.

| Area                      | Design contract                                                                                | Frontend                                                                                 |
| ------------------------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| Shell class               | `.shell` + `.main` + `.workspace`                                                              | `.app-shell` + `.workspace` (no `.main`)                                                 |
| Nav                       | 52px fixed, icon buttons `.nav-brand`                                                          | 72px flex, text labels `.brand`                                                          |
| Breakpoints               | 1040 / 820 / 720 / 520                                                                         | **only** `@media (max-width: 720px)`                                                     |
| `:focus-visible`          | `box-shadow: var(--focus-ring)` (design wins over Objective outline wording; `CAS-FE-CON-007`) | **none**                                                                                 |
| hover / active / disabled | defined on `.nav-item`, `.btn`, etc.                                                           | **none**                                                                                 |
| skeleton / spinner        | `.skeleton`, `.spinner` in `components.html`                                                   | **none**                                                                                 |
| callout variants          | `.callout.ok/.err/.warn`                                                                       | `.callout`, `.error`, `.success`, `.warn` (class names differ)                           |
| Screens                   | 16 design HTML pages                                                                           | 14 product screens exist as React features; Design Index + UI Components are design-only |

---

## 8. CSS Architecture Decision (binding for t02)

**Decision: hybrid global CSS — Token Repository as a new global file; keep component styles global. Do not introduce CSS Modules or Tailwind for o01.**

### What t02 must create

| Path                                        | Role                                                                                                                                                                                                    |
| ------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/frontend/src/shared/styles/tokens.css` | Sole Token Repository: light `:root`, dark `:root[data-theme="dark"]`, system `@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { … } }`, DM Sans `@font-face`, and `--font-sans`. |
| `src/frontend/src/main.tsx`                 | Import `./shared/styles/tokens.css` **before** `./app/styles.css`.                                                                                                                                      |

Do **not** convert `app/styles.css` into CSS Modules in t02. Do **not** move component rules into `shared/styles/` in t02 (t02 out of scope: component token migration).

### Reasons

1. **Tokens require global CSS.** `--color-*` on `:root` / `:root[data-theme="dark"]` cannot live in CSS Modules without leaking `:global`; `FL-FE-STYLE-001` already specifies a global token file.
2. **The app and the design HTML already share a global class vocabulary** (`.side-nav`, `.workspace`, `.segmented`, `.callout`). CSS Modules would hash those names and break 1:1 mapping to `docs/design/*.html` during t06–t09 visual conformance.
3. **Current code is already one global sheet.** A Modules migration is a rewrite, not a style-conformance prerequisite, and would expand t02 beyond its boundary.
4. **Tailwind is out of Objective scope** (第三方 UI library) and is not in the confirmed stack.
5. **Layered global imports are enough.** `tokens.css` (t02) + existing `app/styles.css` (migrated in t06–t09) matches CSS Open Q “單一全域 CSS file vs. 根 import 分層”. Choose **根 import 分層**: two global files, one import root (`main.tsx`).

### Explicitly rejected

| Option                                        | Why not                                                           |
| --------------------------------------------- | ----------------------------------------------------------------- |
| CSS Modules for tokens                        | `:root` tokens must be document-global.                           |
| CSS Modules for all components in t02         | Out of t02 scope; fights design HTML class names.                 |
| Tailwind / utility CSS                        | Not in stack; Objective out of scope.                             |
| Keep defining colors only in `app/styles.css` | t02 must establish `shared/styles/` as the token source of truth. |

---

## 9. initTheme Location Recommendation (binding intent for t03)

**Recommendation: Vite entry top-level — `initTheme()` in `src/frontend/src/shared/theme/`, invoked as the first statement in `src/frontend/src/main.tsx` before `createRoot`.**

Do **not** use `index.html` inline script as the primary implementation.

### Reasons

1. **CAS-FE-INT-002** requires a synchronous read before React mount. `main.tsx` top-level satisfies that; the current `useEffect` does not.
2. **STS-TC-UNIT-010** tests `initTheme` as a TypeScript function. An HTML inline script is not in the Vitest graph without a second harness.
3. **FL-FE-STYLE-002** places ThemeManager under `shared/theme/`.
4. **t05 CSP** (`CAS-FE-INT-004`, `NFR-CSP-001`) is simpler if bootstrap is a module, not an inline script (no nonce/hash for theme init).
5. First painted chrome is created by React. Setting `data-theme` (or removing it for system) before `createRoot` is enough to avoid a themed FOUC of the shell. The blank `#root` before the module loads has no chrome to flash.

### Rejected primary option: `index.html` inline script

Faster at HTML parse time, but duplicates the TypeScript contract, is not UNIT-010-testable, and collides with upcoming CSP work. If t03 visual checks still show a flash, t03/t05 may add a **CSP-hashed** inline duplicate; `initTheme` in `shared/theme/` remains the source of truth.

### t03 must also correct (not t01 work)

- Key `"theme"`; values `"light" | "dark" | "system"`; default `"system"`; try-catch.
- System mode: **omit** `data-theme` (do not write `"system"`).
- Apply attribute only on `document.documentElement`.
- Stop putting `data-theme` on `.app-shell`.

---

## 10. Decisions Consumed By Later Tasks

| Task    | Decision / fact from this report                                                                                                                                                                                                                                                                                                                                                                                                                              |
| ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| t02     | Global `shared/styles/tokens.css`; import from `main.tsx` before `app/styles.css`; hex grep exception = token definitions only; add DM Sans woff2 + `@font-face`; copy light tokens from `docs/design/components.html` and dark from `docs/design/dark/_dark.css`; include system media query. Recommended extra in tokens.css: `html { font-size: 14px }` (Objective §4; not listed in t02 in-scope — include unless t02 boundary is read as forbidding it). |
| t03     | `initTheme` at Vite entry top-level from `shared/theme/`; fix storage key/default/try-catch/system attribute.                                                                                                                                                                                                                                                                                                                                                 |
| t04     | No FontLoader today; locale ids currently BCP-47; dir is a one-liner in `providers.tsx`.                                                                                                                                                                                                                                                                                                                                                                      |
| t05     | No CSP yet; no inline theme script to preserve.                                                                                                                                                                                                                                                                                                                                                                                                               |
| t06–t09 | 97 hex in `app/styles.css`; 2 physical direction properties; class-name drift vs design; missing breakpoints and component states. Focus ring = `box-shadow: var(--focus-ring)` per design, not Objective `outline`.                                                                                                                                                                                                                                          |

---

## 11. Sources Read

- `src/frontend/src/**` (CSS, entry, providers, shell, package/vite config)
- `docs/design/components.html` (`:root` token list)
- `docs/design/dark/_dark.css` (Nocturne `:root`)
- `docs/design/App.html` (shell / class vocabulary)
- `docs/specs/cas.md` §7, `docs/specs/css.md` §4, `docs/specs/sts.md` INT-014/015
- Objective `o01-frontend-style-conformance`
- Task + Boundary `o01-t01-gap-analysis`

`docs/design/README.md` was not present on this branch; screen HTML and `_dark.css` were used as the design contract.
