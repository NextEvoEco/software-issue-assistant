# Execution Memory

This file stores durable, non-obvious facts that should survive across sessions.

Use it for information that is important to remember but does not belong in `status.md`, a task file, or an evidence file.

---

## When To Write Here

Add an entry when you discover:

- a confirmed constraint that is easy to forget
- a recurring caveat
- a repository behavior not obvious from filenames alone
- a handoff note useful to future AI sessions
- a durable UI design decision or approved deviation not obvious from `docs/design/`

Do not use this file for:

- current task progress
- general project overview that belongs in context files
- implementation evidence that belongs in evidence artifacts

---

## Entry Format

Add new entries at the top using this structure:

```text
## YYYY-MM-DD - Short Title

- Type: constraint | caveat | handoff | decision | other
- Scope: {what part of the project this affects}
- Detail: {the durable fact}
- Source: {how this was learned}
```

---

## Entries

## 2026-09-10 - o01 t09 Focus Outline And Arabic Fallback

- Type: decision
- Scope: `src/frontend/src/app/styles.css`, fonts, component states
- Detail: `:focus-visible` is `outline: 2px solid var(--color-primary); outline-offset: 2px` (light `#4a6fa5`, dark `#9184d9`). Do **not** restore `outline: 0` + `box-shadow: var(--focus-ring)` even though `docs/design/components.html` uses the glow. `--focus-ring` stays in `tokens.css` only. Hover uses `--color-primary-strong` (there is no `--color-primary-hover`). Disabled is `opacity: 0.48` / `cursor: not-allowed`. `--font-sans` stays equal to the design token list; Arabic fallback is `body { font-family: var(--font-sans), "Noto Sans Arabic", system-ui, sans-serif }` with **no** Arabic CDN. Field-error helpers sit **below** the `<label>`, not inside it (keeps `getByLabelText`). o01 implementation tasks t01–t09 are complete; next is the acceptance report, not t10.
- Source: `/adc-execution task o01/t09`

## 2026-09-10 - o01 t08 RTL Is dir Plus Logical CSS

- Type: decision
- Scope: `src/frontend/src/app/styles.css`, `lint:rtl`, Arabic layout
- Detail: RTL comes only from `LocaleManager` `dir="rtl"` plus logical properties. Do **not** add `[dir="rtl"]` overrides or icon `scaleX(-1)`. `.app-shell` is `flex-direction: row` so `dir=rtl` puts the 72px nav on the physical right; do not copy design ar `position:fixed; left:0` / `margin-left:52px` (those design HTML files still use physical left). `.auth-actions.end` uses `justify-content: end`. `lint:rtl` also flags `text-align/float left|right`, `left:`/`right:`, and `[dir=`. All 16 `docs/design/ar/` and `docs/design/dark/ar/` HTML pages exist. English copy in RTL may move punctuation; Arabic fonts are t09.
- Source: `/adc-execution task o01/t08`

## 2026-09-10 - o01 t07 Dark Theme Is Token-Driven Nocturne

- Type: decision
- Scope: `src/frontend/src/app/styles.css`, dark visual conformance
- Detail: Dark screens use the same tokenized component CSS as light; `:root[data-theme="dark"]` (t02) supplies Nocturne (`--color-bg #161826`, `--color-primary #9184d9`). Theme switch is `data-theme` only — do not write per-element styles in JS. `.auth-card button` / `.dialog button` must stay `:not(.primary-button)` so Sign in / Save / Send keep `--color-primary`. System dark also sets `color-scheme: dark`. All 16 English dark HTML pages exist under `docs/design/dark/`; Design Index and Components remain non-routes. Do not put hex back into `app/styles.css`. FOIT was checked by computed-style toggle (text stays opaque, font unchanged), not a Performance-panel recording. jsdom does not resolve `background: var(--color-*)` to RGB.
- Source: `/adc-execution task o01/t07`

## 2026-09-10 - o01 t06 Light Component CSS Tokenization

- Type: decision
- Scope: `src/frontend/src/app/styles.css`, `lint:colors` / `lint:rtl`
- Detail: Component CSS is fully tokenized (`var(--color-*)`, `var(--font-sans)`, `var(--space-*)`, `var(--radius-*)`, `var(--focus-ring)`). `--color-on-primary` (`#fff`) was added in `tokens.css` for text on primary buttons/brand. Physical `padding/margin/border-left|right` are gone (`border-inline-end`, `padding-inline-start`). `lint:colors` / `lint:rtl` no longer exempt `app/styles.css`. Flex shell (72px labeled nav) is kept; do not copy design `position:fixed; left:0` / `margin-left:52px`. Login remains in-shell `.auth-grid`, not design `.auth-page`. Design Index and Components HTML are not SPA routes. Hover/disabled/skeleton stay t09.
- Source: `/adc-execution task o01/t06`

## 2026-09-10 - o01 t05 Bootstrap Order And CSP font-src

- Type: decision
- Scope: SPA bootstrap (`src/frontend/index.html`, `src/frontend/src/main.tsx`, Vite, FastAPI)
- Detail: Token CSS is a `<head>` stylesheet before the React module script (source HTML + production `dist/index.html`). Vite default emitted script-before-CSS; a post `transformIndexHtml` plugin (`stylesheets-before-module-scripts`) plus `build.cssCodeSplit: false` keeps one CSS file in head first. `initTheme()` stays the first statement after imports in `main.tsx`. LocaleManager is **not** called from `main.tsx`; `providers.tsx` uses `useLayoutEffect`. CSP value is exactly `font-src 'self' https://fonts.googleapis.com https://fonts.gstatic.com` (no wildcard, no extra directives) in HTML meta, Vite `server`/`preview` headers (`FONT_SRC_CSP` in `src/frontend/src/shared/csp.ts`), and FastAPI `FontSrcCspMiddleware`. `tsconfig.json` excludes test files so `tsc --noEmit` can build.
- Source: `/adc-execution task o01/t05`

## 2026-09-10 - o01 t04 LocaleManager And FontLoader Contract

- Type: decision
- Scope: LocaleManager (`src/frontend/src/shared/locale/`), FontLoader (`src/frontend/src/shared/fonts/`)
- Detail: LocaleManager is a module singleton (`LocaleManager.init`), not a class. Style locales are `en` / `zh-TW` / `zh-CN` / `ja` / `ko` / `ar` / `es` / `fr` / `ru` (CIS `de` is not used). `ar` → `dir="rtl"`; others → `dir="ltr"`. CJK locales call `loadCJKFont` with the style id; non-CJK do not. CDN URLs live in `LOCALE_CDN_URLS` (`Noto+Sans+{TC|SC|JP|KR}:wght@400;500;700&display=swap`). Idempotency is same-href `<link rel="stylesheet">` in `<head>`. App storage still uses `sia.locale` with BCP-47 ids (`en-US`, `ja-JP`, …); aliases map those onto style locales. `providers.tsx` still owns `lang` / `sia.locale` and calls `LocaleManager.init` after mount. Do not call LocaleManager from `main.tsx` until t05. Do not add Arabic font-family rules here (t09).
- Source: `/adc-execution task o01/t04`

## 2026-09-10 - o01 t03 Theme Storage And Attribute Contract

- Type: decision
- Scope: ThemeManager (`src/frontend/src/shared/theme/`)
- Detail: `localStorage` key is `"theme"` (not `sia.theme`). Values `"light" \| "dark" \| "system"`; missing/invalid/throw → `"system"`. `"system"` **removes** `data-theme` on `<html>` (never writes `"system"`). Attribute is only on `document.documentElement`. `initTheme()` is the first statement in `main.tsx`. Hook file is `useTheme.tsx`. Personal Settings applies theme immediately; Save is for profile/locale only.
- Source: `/adc-execution task o01/t03`

## 2026-09-10 - o01 t02 Token Lint Exceptions And DM Sans Subsets

- Type: decision
- Scope: o01 Token Repository (`src/frontend/src/shared/styles/`), `lint:colors` / `lint:rtl`, DM Sans bundle
- Detail: `npm run lint:colors` and `lint:rtl` scan `src/frontend/src/**/*.css`. Authorized exceptions: (1) hex/rgba/hsl only as CSS custom-property **definitions** in `shared/styles/`; (2) entire `app/styles.css` until t06/t08 migrate component colors and logical properties. Stray literals elsewhere must fail the script. DM Sans is vendored as latin + latin-ext variable woff2 (normal + italic) under `src/frontend/src/assets/fonts/`; the family has no cyrillic subset, so `ru` uses system fallback. Token file path remains `src/frontend/src/shared/styles/tokens.css`, imported first from `main.tsx`.
- Source: `/adc-execution task o01/t02`

## 2026-09-10 - o01 t01 CSS Architecture And initTheme Decisions

- Type: decision
- Scope: o01 Frontend Style Conformance (t02 Token Repository and t03 ThemeManager)
- Detail: Live frontend is `src/frontend/src/` (not `frontend/src/`) with one global stylesheet `app/styles.css`, no CSS Modules, no Tailwind, no CSS custom properties, no woff2. t02 must add global `src/frontend/src/shared/styles/tokens.css` and import it from `main.tsx` before `app/styles.css`; do not adopt CSS Modules or Tailwind for o01. PR-blocking hex/rgba grep must treat token **definitions** in `shared/styles/` as the STS “合法例外”; component CSS stays zero-hex. t03 `initTheme` belongs at Vite entry top-level (`shared/theme/`, first statement of `main.tsx`), not as the primary `index.html` inline script. Full write-up: `docs/reports/gap/o01-gap-analysis.md`.
- Source: `/adc-execution task o01/t01` gap analysis

## 2026-08-31 - Objective And Full Spec Chain Confirmed Without Formal Review

- Type: decision
- Scope: `o00-software-issue-assistant-product-baseline` Objective and its downstream SRS, SDS,
  STS, CAS, CIS, CSS specifications and Boundaries
- Detail: All seven artifacts were still `status: draft` (Objective unconfirmed) while
  `.adc/status.md` incorrectly labeled the Objective "approved". Rather than running
  `/adc-review` on each of the 7 artifacts individually, the human user explicitly instructed
  marking all of them confirmed directly so `/adc-plan task` could proceed. Status/confirmation
  fields were updated in the Objective, the six `docs/specs/*.md` files, and the six
  `docs/workflow/boundaries/*-b00-*.md` Boundary files. Content of the artifacts was not
  otherwise changed. Future sessions should not assume `/adc-review` was ever run on these
  artifacts even though they are marked confirmed.
- Source: user instruction

## 2026-08-10 - Specification Requirements Baseline Has Two Routes

- Type: decision
- Scope: Specification Phase, downstream generation, planning, impact analysis, and traceability
- Detail: The front of Specification Phase selects exactly one requirements baseline route:
  consolidated SRS (`srs`) owned by System Analyst, or the complete role-split set owned by
  Requirements Facilitator (Functional Requirements / `FR-*`), Technical Architect
  (Non-Functional Requirements / `NFR-*`), and Product Manager (Business Analysis / `BA-*`).
  SDS, STS, task planning, impact analysis, and RTM must preserve the selected route and
  must not mix SRS with role-split artifacts.
- Source: user clarification

## 2026-07-29 - Technical Track Uses Objective-Style Paths

- Type: constraint
- Scope: goal, intent, interview, objective, and task artifacts
- Detail: Technical-track artifacts do not use a separate ID prefix. They use standard
  Objective-style `o{NN}` paths for goal, intent, interview, objective, and any Phase 3
  task artifacts under `docs/workflow/tasks/o{NN}/`. The technical track is identified by
  metadata (`track: technical`), owner role, references, and content boundary. The
  Technical Architect role and `.adc/skills/interview/engineering.md` own the rules. If a
  requirement-track interview surfaces a technical concern, branch off the next technical
  `o{NN}` Objective rather than resolving architecture questions inside the requirement
  interview, and cross-reference both artifacts.
- Source: user instruction

## 2026-07-29 - UI Design Source Of Truth

- Type: constraint
- Scope: UI planning, implementation, review, and verification
- Detail: For UI-related work, read `docs/design/README.md` and the relevant screen files in `docs/design/`. Treat them as the implementation contract unless an objective or task explicitly records an approved deviation.
- Source: user instruction

## 2026-08-10 - Interview Stages Split By Baseline Responsibility

- Type: decision
- Scope: interview dispatch, technical roles, specification generation, review, and loops
- Detail: The role-split specification interviews use `sba`, `sfr`, and `snfr`. The former
  technical stage is split into `engineering`, which initializes confirmed
  `docs/engineering/` context on a technical `o{NN}` Objective, and `snfr`, which clarifies measurable
  role-split Non-Functional Requirements. SRS remains a separate consolidated route. Task and
  test loops must select exactly one complete baseline route and must not mix SRS with SBA/SFR/SNFR.
- Source: user clarification
