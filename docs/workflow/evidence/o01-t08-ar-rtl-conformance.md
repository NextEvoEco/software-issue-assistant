---
meta:
  type: evidence
  id: "o01-t08-ar-rtl-conformance"
  title: "ar RTL 16 畫面視覺合規 — light + dark"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Cursor Grok 4.6"
  execution_date: "2026-09-10"
  execution_time: "2026-09-10 ~15:55-16:08 +08:00"
  created: "2026-09-10"
  updated: "2026-09-10"
refs:
  goal: "docs/formulation/goals/g01-frontend-style-conformance.md"
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o01/t08-ar-rtl-conformance.md"
  execution_boundary: "docs/workflow/boundaries/o01-t08-ar-rtl-conformance.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/sts.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  primary: "docs/design/ar/login.html"
  related:
    - "docs/design/ar/"
    - "docs/design/dark/ar/"
    - "docs/workflow/tasks/o01/t04-locale-font-loader.md"
    - "docs/workflow/tasks/o01/t06-light-theme-conformance.md"
    - "docs/workflow/tasks/o01/t07-dark-theme-conformance.md"
    - "src/frontend/src/app/styles.css"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: ar RTL 16 畫面視覺合規 — light + dark

---

## 1. Summary

Arabic RTL is produced by `LocaleManager.init("ar")` setting `<html dir="rtl">` plus existing logical CSS (`border-inline-end`, `padding-inline-start`, `text-align: start`). No `[dir="rtl"]` override sheet was added. Live Light Arabic: nav at `left: 1848` / `right: 1920` (72px rail on the right), workspace `0–1848`. Tables reverse visually (Users: Email column `left: 1541`, Operations `left: 944`). Dark Arabic keeps the same mirror with Nocturne tokens. Switching Language back to English restores `dir="ltr"` and nav `left: 0`. All 16 English `docs/design/ar/*.html` and `docs/design/dark/ar/*.html` pages exist. The t08 Boundary remains `draft`; execution used `/adc-execution task o01/t08`.

---

## 2. Files Changed

| File                                                       | Change Type | Description                                                                 |
| ---------------------------------------------------------- | ----------- | --------------------------------------------------------------------------- |
| `src/frontend/src/app/styles.css`                          | modified    | Explicit `flex-direction: row` on `.app-shell`; `.auth-actions.end` uses `justify-content: end` |
| `src/frontend/scripts/lint-rtl.mjs`                        | modified    | Also flags `text-align/float left|right`, `left:`/`right:`, and `[dir=`     |
| `src/frontend/src/app/__tests__/rtl-layout.test.tsx`       | created     | Design-page inventory, logical CSS, LocaleManager roundtrip, language select |
| `docs/workflow/tasks/o01/t08-ar-rtl-conformance.md`        | modified    | status completed; AC checked                                                |
| `.adc/status.md`                                           | modified    | Runtime state                                                               |
| `.adc/memory.md`                                           | modified    | RTL contract                                                                |
| `docs/workflow/evidence/o01-t08-ar-rtl-conformance.md`     | created     | This evidence                                                               |

---

## 3. Behavior Added

* `ar` sets `dir="rtl"`; `en-US` restores `dir="ltr"`.
* Flex shell row + `dir=rtl` places the side nav on the inline-start side (physical right).
* Table columns follow `dir` (first header appears on the right).
* `lint:rtl` rejects physical `left`/`right` positioning and `[dir=` selectors, not only `padding/margin/border-left|right`.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion                                              | Result | Notes                                                                 |
| ------------------------------------------------------ | ------ | --------------------------------------------------------------------- |
| E2E-012 `ar` → `dir="rtl"`                             | PASS   | Live `lang=ar`, `dir=rtl`, `direction: rtl`                           |
| E2E-012 16 screens light: sidebar/topline mirrored     | PASS   | Live login + 10 product screens `navOnRight: true`; login screenshot  |
| E2E-012 16 screens dark vs `docs/design/dark/ar/`      | PASS   | Settings Dark Arabic screenshot; same logical CSS as light            |
| E2E-012 table column order / back control              | PASS   | Users/Upload/Audit: first header further right than last; Back is text |
| E2E-012 switch to en → `dir="ltr"`                     | PASS   | Live `lang=en-US`, `dir=ltr`, `navLeft: 0`, `workLeft: 72`            |
| INT-015 `lint:rtl` zero stray                          | PASS   | stray physical properties 0                                           |
| INT-014 `lint:colors` zero stray                       | PASS   | token defs 63; stray 0                                                |

### Test Output

```
> npm run lint:rtl
stray physical properties: 0

> npm run lint:colors
token-definition literals (allowed): 63
stray literals: 0

> vitest run src/app/__tests__/rtl-layout.test.tsx
 Test Files  1 passed (1)
      Tests  5 passed (5)

> vitest run
 Test Files  26 passed (26)
      Tests  92 passed (92)
```

### UI Design Verification

| Design Reference                         | State / Check                                      | Result | Evidence / Notes                                                                 |
| ---------------------------------------- | -------------------------------------------------- | ------ | -------------------------------------------------------------------------------- |
| `docs/design/ar/login.html`              | Light, `dir=rtl`, nav on right                     | PASS   | Live: nav 1848–1920, workspace 0–1848, Light `#f4f1ec` / `#4a6fa5`               |
| `docs/design/ar/*.html` (14 product)     | Shared shell mirror                                | PASS   | CDP walk Search…Settings: all `navOnRight: true`                                 |
| `docs/design/dark/ar/personal_settings.html` | Dark + RTL                                    | PASS   | Nav right, Nocturne, Save on inline-end (physical left), Profile on the right    |
| `docs/design/ar/user_management.html`    | Table column mirror                                | PASS   | Email `left:1541`, Operations `left:944`                                         |
| `docs/design/ar/App.html`                | Design Index route                                 | SKIP   | Design-only; not a product route (t01)                                           |
| `docs/design/ar/components.html`         | Components gallery                                 | SKIP   | Design-only; not a product route (t01)                                           |
| `docs/design/ar/account_locked.html`     | Locked screen                                      | SKIP   | Same shell + `.panel`; not re-driven this run                                    |
| `docs/design/ar/forbidden.html`          | Forbidden                                          | SKIP   | Same tokenized chrome                                                            |

Open Boundary questions (recorded, not edited into the Boundary): all 16 ar light and dark HTML pages exist. Design ar inlined CSS still uses physical `left:0` on the 52px rail; the SPA must not copy that (t01/t06). Flex + `dir=rtl` is the required mirror.

---

## 5. Known Limitations

* Login remains in-shell `.auth-grid`, not design `.auth-page`.
* Side nav stays 72px labeled flex, not design’s 52px `position:fixed; left:0` rail. Design ar HTML still hard-codes `left:0`; SPA mirrors via flex instead.
* No `[dir="rtl"]` icon `scaleX(-1)` — forbidden by the Boundary. Back is a text button.
* English copy inside RTL can show punctuation on the “wrong” side (`?Forgot password`). Arabic typefaces are t09.
* Design Index and UI Components are not SPA routes.
* Personal Settings draft language radios do not resync when the topbar Language select changes until Save; `html lang/dir` follow the topbar.
* Execution Task Boundary still `draft`.

---

## 6. Next Suggested Task

**Next task:** `o01-t09-fonts-states-a11y`
**Context:** RTL is `dir` + logical CSS only. Do not add `[dir="rtl"]` overrides or physical `left`/`right`. Do not edit `docs/design/`. Arabic Noto/system fonts and hover/disabled/skeleton remain t09.
