---
meta:
  type: evidence
  id: "o01-t09-fonts-states-a11y"
  title: "多語字型 + 元件狀態 + a11y — 9 locales + hover/focus/disabled + keyboard"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Cursor Grok 4.6"
  execution_date: "2026-09-10"
  execution_time: "2026-09-10 ~16:11-16:30 +08:00"
  created: "2026-09-10"
  updated: "2026-09-10"
refs:
  goal: "docs/formulation/goals/g01-frontend-style-conformance.md"
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o01/t09-fonts-states-a11y.md"
  execution_boundary: "docs/workflow/boundaries/o01-t09-fonts-states-a11y.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/sts.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  primary: "docs/design/components.html"
  related:
    - "docs/workflow/tasks/o01/t04-locale-font-loader.md"
    - "docs/workflow/tasks/o01/t05-bootstrap-csp.md"
    - "docs/workflow/tasks/o01/t06-light-theme-conformance.md"
    - "docs/workflow/tasks/o01/t07-dark-theme-conformance.md"
    - "src/frontend/src/app/styles.css"
    - "src/frontend/src/shared/fonts/FontLoader.ts"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: 多語字型 + 元件狀態 + a11y — 9 locales + hover/focus/disabled + keyboard

---

## 1. Summary

t09 adds the last o01 conformance layer. DM Sans stays same-origin woff2 (no Google Fonts `family=DM+Sans`). CJK locales inject one Noto Sans `{TC|SC|JP|KR}` stylesheet each (all HTTP 200; repeating the locale does not add a second `<link>`). Arabic uses the existing token stack plus `"Noto Sans Arabic", system-ui` on `body` with no Arabic CDN request; `العربية` rendered without tofu. Component states use tokens only: hover `--color-primary-strong` (no `--color-primary-hover` token), disabled `opacity: 0.48` / `cursor: not-allowed`, `:focus-visible` `outline: 2px solid var(--color-primary); outline-offset: 2px` (replacing `outline: 0` + `--focus-ring` box-shadow). Login empty password and Settings empty display name show `.field-error` + `.helper.err` below the field. Skeleton/spinner/callout (error/success/warning) are tokenized. Vitest 27 files / 99 tests passed; `lint:colors` stray 0; `lint:rtl` stray 0. The t09 Boundary remains `draft`; execution used `/adc-execution task o01/t09`.

---

## 2. Files Changed

| File                                                            | Change Type | Description                                                                 |
| --------------------------------------------------------------- | ----------- | --------------------------------------------------------------------------- |
| `src/frontend/src/app/styles.css`                               | modified    | Outline focus ring; hover/active/disabled; spinner/skeleton; field-error; Arabic fallback on `body` |
| `src/frontend/src/features/auth/AuthScreens.tsx`                | modified    | Empty-field validation; warning callout; skeleton preview                   |
| `src/frontend/src/features/settings/PersonalSettingsScreen.tsx` | modified    | Empty-name field-error; spinner while saving                                |
| `src/frontend/src/app/__tests__/fonts-states-a11y.test.ts`      | created     | Font CDN map, outline contract, tokenized states                            |
| `src/frontend/src/app/__tests__/light-theme-css.test.ts`        | modified    | Assert 2px outline instead of `var(--focus-ring)` in component CSS          |
| `src/frontend/src/features/auth/__tests__/auth.test.tsx`        | modified    | Empty login field-error                                                     |
| `src/frontend/src/features/settings/__tests__/settings.test.tsx`| modified    | Empty display-name field-error                                              |
| `docs/workflow/tasks/o01/t09-fonts-states-a11y.md`              | modified    | status completed; AC checked                                                |
| `.adc/status.md`                                                | modified    | Runtime state                                                               |
| `.adc/memory.md`                                                | modified    | Focus-ring / Arabic stack contract                                          |
| `docs/workflow/evidence/o01-t09-fonts-states-a11y.md`           | created     | This evidence                                                               |

---

## 3. Behavior Added

* `:focus-visible` uses a 2px `--color-primary` outline (light `#4a6fa5`, dark `#9184d9`); `outline: 0` / box-shadow focus is gone from `app/styles.css`.
* Primary hover/active uses `--color-primary-strong`; disabled controls use `opacity: 0.48` and `cursor: not-allowed`.
* Empty login/settings fields get a danger border and a helper message below the control.
* Login Account states show warning callout + skeleton; Save shows a 14px spinner while `saving`.
* `body` font-family keeps `var(--font-sans)` and appends `"Noto Sans Arabic", system-ui` without changing the `--font-sans` token.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion                                              | Result | Notes                                                                 |
| ------------------------------------------------------ | ------ | --------------------------------------------------------------------- |
| E2E-013 en: DM Sans self-hosted, no DM Sans CDN        | PASS   | `http://127.0.0.1:5175/src/assets/fonts/DM-Sans-latin-wght-normal.woff2`; `dmSansCdn: []` |
| E2E-013 zh-TW/zh-CN/ja/ko Noto CSS once, 200           | PASS   | One link each; `fetch` status 200; repeating locale did not duplicate |
| E2E-013 ar: no font CDN 404, Arabic displays           | PASS   | `LOCALE_CDN_URLS.ar === null`; no Noto Sans Arabic URL; `العربية` visible |
| E2E-013 9 locales × light + dark, no tofu              | PASS   | Language option glyphs (zh/ja/ko/fr/es/ru/ar) + live ar light/dark    |
| E2E-013 no CSP font-src console block                  | PASS   | CSP `font-src 'self' https://fonts.googleapis.com https://fonts.gstatic.com`; CJK CSS and Noto faces loaded |
| E2E-014 hover uses primary-hover or equivalent token   | PASS   | `--color-primary-strong` (`#315f9f` light / `#b5abfc` dark). Forced `:hover` Send → `rgb(49, 95, 159)` / `rgb(181, 171, 252)` |
| E2E-014 active/pressed                                 | PASS   | `.primary-button:active:not(:disabled)` → `--color-primary-strong`    |
| E2E-014 disabled opacity + `not-allowed`               | PASS   | Live Submit Feedback: `opacity: 0.48`, `cursor: not-allowed`          |
| E2E-014 `:focus-visible` 2px primary, offset 2px       | PASS   | Light outline `rgb(74, 111, 165)`; dark `rgb(145, 132, 217)`. Computed 1.6px / 1.6px offset at ~125% DPI (= 2px CSS) |
| E2E-014 skeleton + spinner tokens                      | PASS   | Skeleton 16px token gradient (live); spinner 14×14 CSS + Save button  |
| E2E-014 error/success/warning callouts                 | PASS   | Login Account states; live dark `#f87171` / `#4ade80` / `#fbbf24`     |
| E2E-014 form error border + message below              | PASS   | Login empty password; Settings empty display name                     |
| E2E-014 Tab focus ring on interactive controls         | PASS   | Global `:focus-visible`; live Search ring; no `outline: 0`/`none`     |
| E2E-014 light + dark                                   | PASS   | Login light + Arabic dark screenshots; hover/focus measured both      |
| INT-014 `lint:colors` zero stray                       | PASS   | token defs 63; stray 0                                                |
| INT-015 `lint:rtl` zero stray                          | PASS   | stray physical properties 0                                           |

### Test Output

```
> npm test
 Test Files  27 passed (27)
      Tests  99 passed (99)

> npm run lint:colors
token-definition literals (allowed): 63
stray literals: 0

> npm run lint:rtl
stray physical properties: 0

> npm run test:a11y
 Test Files  6 passed (6)
      Tests  33 passed (33)
```

### UI Design Verification

| Design Reference                    | State / Check                                         | Result | Evidence / Notes                                                                 |
| ----------------------------------- | ----------------------------------------------------- | ------ | -------------------------------------------------------------------------------- |
| `docs/design/components.html`       | Focus ring vs SPA                                     | PASS   | Intentional deviation: design uses `box-shadow: var(--focus-ring)`; SPA uses objective outline 2px `--color-primary` |
| `docs/design/components.html`       | Disabled `.btn[disabled]` opacity .48 / not-allowed   | PASS   | Live Submit Feedback `opacity: 0.48`, `cursor: not-allowed`                      |
| `docs/design/components.html`       | Spinner 14px; skeleton 16px token gradient            | PASS   | CSS 14×14 spinner; live skeleton `height: 16px` with `--color-border`/`--color-surface` |
| `docs/design/components.html`       | Field error danger border + helper below              | PASS   | Login light: pink field + "Password is required."; dark danger border `#f87171`  |
| `docs/design/login.html`            | Light login states                                    | PASS   | Callouts + skeleton + field-error                                                |
| `docs/design/dark/` + ar            | Dark + Arabic glyphs                                  | PASS   | Nocturne `#161826` / `#9184d9`; `العربية` on language select                     |
| Language select 9 locales           | CJK CDN + Latin/Cyrillic/Arabic display               | PASS   | TC/SC/JP/KR CSS 200 once each; ru `Русский`; ar no extra CDN                     |

Open Boundary questions (recorded, not edited into the Boundary):

1. Arabic stack: named `Noto Sans Arabic` is appended on `body` only (no CDN). `--font-sans` still matches `docs/design/components.html`.
2. Focus ring: outline 2px per objective/AC, not design box-shadow. `--focus-ring` remains in `tokens.css` unused by component CSS.
3. `npm run test:a11y` already runs `vitest run src/shared` (33 passed); no extra axe suite was added.

---

## 5. Known Limitations

* There is no `--color-primary-hover` token; hover uses `--color-primary-strong` (allowed “or equivalent”).
* `--font-sans` was not extended (would break the t02 design-equality test). Arabic fallback is on `body`, not the token.
* `ru` still has no DM Sans cyrillic subset; display uses later stack faces (`Segoe UI` / `sans-serif`).
* Native `<option>` labels may use OS UI fonts; product chrome uses the CSS stack.
* Spinner on Save is 50ms; live screenshot used login skeleton + CSS contract, not a frozen Saving… frame.
* Computed outline 1.6px is 2px CSS at ~125% display scaling.
* Design Index / Components HTML are not SPA routes.
* Execution Task Boundary still `draft`.

---

## 6. Next Suggested Task

**Next task:** o01 acceptance report (no t10)
**Context:** All o01 implementation tasks t01–t09 are done. Do not add `[dir="rtl"]` CSS, hex in `app/styles.css`, or a 20th `--color-*` token. Focus ring stays outline 2px `--color-primary`. Do not edit `docs/design/`.
