---
meta:
  type: evidence
  id: "o01-t05-bootstrap-csp"
  title: "Bootstrap 統合 + CSP — 四模組初始化順序 + font-src header"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Cursor Grok 4.6"
  execution_date: "2026-09-10"
  execution_time: "2026-09-10 ~14:51-15:05 +08:00"
  created: "2026-09-10"
  updated: "2026-09-10"
refs:
  goal: "docs/formulation/goals/g01-frontend-style-conformance.md"
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o01/t05-bootstrap-csp.md"
  execution_boundary: "docs/workflow/boundaries/o01-t05-bootstrap-csp.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/sts.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  primary: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  related:
    - "docs/workflow/evidence/o01-t04-locale-font-loader.md"
    - "docs/workflow/evidence/o01-t03-theme-manager.md"
    - "docs/workflow/evidence/o01-t02-token-repository.md"
    - "src/frontend/index.html"
    - "src/frontend/src/main.tsx"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: Bootstrap 統合 + CSP — 四模組初始化順序 + font-src header

---

## 1. Summary

Fixed the SPA bootstrap sequence for Token CSS, `initTheme()`, LocaleManager, and FontLoader, and declared CSP `font-src` without wildcards. Token CSS is a blocking `<link>` in `index.html` `<head>` and remains imported from `main.tsx` before `app/styles.css`. `initTheme()` still runs before `createRoot`. LocaleManager runs in `useLayoutEffect` after React mount (not from `main.tsx`). Production Vite HTML was reordered so the stylesheet precedes the module script (`cssCodeSplit: false` plus a `transformIndexHtml` plugin). CSP is the same `font-src 'self' https://fonts.googleapis.com https://fonts.gstatic.com` string in `index.html` meta, Vite `server`/`preview` headers, and FastAPI middleware. The t05 Boundary remains `draft`; execution used `/adc-execution task o01/t05`.

---

## 2. Files Changed

| File                                                            | Change Type | Description                                                                 |
| --------------------------------------------------------------- | ----------- | --------------------------------------------------------------------------- |
| `src/frontend/index.html`                                       | modified    | CSP meta + Token CSS `<link>` before the entry script                       |
| `src/frontend/vite.config.ts`                                   | modified    | `cssCodeSplit: false`, CSP headers, stylesheet-before-script plugin         |
| `src/frontend/src/shared/csp.ts`                                | created     | Shared `FONT_SRC_CSP` constant                                              |
| `src/frontend/src/app/providers.tsx`                            | modified    | LocaleManager via `useLayoutEffect`                                         |
| `src/frontend/src/__tests__/bootstrap.test.ts`                  | created     | STS-TC-INT-012                                                              |
| `src/frontend/tsconfig.json`                                    | modified    | Exclude test files so `tsc --noEmit` can build (node:fs in tests)           |
| `src/backend/app/core/csp.py`                                   | created     | Same `FONT_SRC_CSP` value                                                   |
| `src/backend/app/main.py`                                       | modified    | `FontSrcCspMiddleware`                                                      |
| `src/backend/tests/test_app_skeleton.py`                        | modified    | CSP header assertion                                                        |
| `docs/workflow/tasks/o01/t05-bootstrap-csp.md`                  | modified    | status completed; AC checked                                                |
| `.adc/status.md`                                                | modified    | Runtime state                                                               |
| `.adc/memory.md`                                                | modified    | Bootstrap / CSP contract                                                    |
| `docs/workflow/evidence/o01-t05-bootstrap-csp.md`               | created     | This evidence                                                               |

`src/frontend/src/main.tsx` was already in the required order (`tokens.css` then `styles.css`, then `initTheme()`, then `createRoot`) and was not changed.

---

## 3. Behavior Added

* Token CSS is in `<head>` as a stylesheet before the React module script in source HTML and in `dist/index.html`.
* Dark theme `data-theme` and `--color-bg: #161826` are applied by `initTheme()` before React mount.
* After mount, `zh-TW` sets `dir="ltr"` and injects one Noto Sans TC CDN `<link>`.
* CSP `font-src` is declared without `*`, on the SPA HTML, Vite headers, and FastAPI responses.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion                                                                 | Result | Notes                                                                 |
| ------------------------------------------------------------------------- | ------ | --------------------------------------------------------------------- |
| INT-012 before React: `data-theme="dark"` when `localStorage.theme=dark`  | PASS   | `bootstrap.test.ts` calls `initTheme()` then renders `<App>`          |
| INT-012 before React: `--color-bg` computed (`#161826`)                   | PASS   | Token CSS installed in jsdom before `initTheme()`                     |
| INT-012 after mount: `dir` set (`ltr` for zh-TW)                          | PASS   | `useLayoutEffect` → `LocaleManager.init`                              |
| INT-012 FontLoader after LocaleManager; Noto Sans TC link                 | PASS   | `LocaleManager.init` calls `loadCJKFont` synchronously                |
| INT-012 sequence does not throw                                           | PASS   |                                                                       |
| CSP `font-src` `'self'` + googleapis + gstatic, no wildcard               | PASS   | `index.html` meta, Vite headers, FastAPI `/api/health` header         |
| Live DevTools console has no font CSP block                               | SKIP   | Policy declared; live Chromium console not run this session           |
| Token CSS in `<head>` before React `<script>` (no FOCT)                   | PASS   | Source `index.html` + `dist/index.html` after plugin reorder          |
| Live first-paint FOCT (white flash)                                       | SKIP   | Mechanism covered; Performance panel not run                          |

### Test Output

```
> vitest run -t bootstrap
 Test Files  1 passed | 22 skipped (23)
      Tests  6 passed | 71 skipped (77)

> vitest run
 Test Files  23 passed (23)
      Tests  77 passed (77)

> npm run lint:colors
stray literals: 0

> npm run lint:rtl
stray physical properties: 0

> python -m pytest tests/test_app_skeleton.py::test_csp_font_src_header_matches_cas_contract -q
1 passed

> npm run build
 tsc --noEmit && vite build
 dist/assets/style-CWwr2fcT.css  (cssCodeSplit: false, single CSS file)
 dist/index.html: stylesheet then module script
```

`tests/test_app_skeleton.py::test_settings_require_jwt_secret` still fails when `.env` supplies `JWT_SECRET` (pre-existing; not introduced by t05). CSP assertion passed in isolation.

### UI Design Verification

| Design Reference | State / Check                                      | Result | Evidence / Notes                                      |
| ---------------- | -------------------------------------------------- | ------ | ----------------------------------------------------- |
| n/a (bootstrap)  | Production `dist/index.html` CSS before JS         | PASS   | `<link rel="stylesheet" …style-CWwr2fcT.css>` then JS |
| n/a (bootstrap)  | First-paint dark without flash                     | SKIP   | Covered by pre-React `initTheme` + head CSS           |

---

## 5. Known Limitations

* LocaleManager is still not called from `main.tsx`. CIS puts it in the React phase; t05 uses `useLayoutEffect` to set `dir` before paint.
* CSP is `font-src` only. No `default-src`, so other fetch directives stay unrestricted. Expanding the policy would be out of CAS-FE-INT-004.
* FastAPI CSP headers apply to API responses; the Vite SPA also has the HTML meta and Vite `server`/`preview` headers.
* Live DevTools CSP / FOCT observation was not run.
* `tsconfig.json` excludes test files so app `tsc` does not require `@types/node`.
* Execution Task Boundary still `draft`.
* Vite's default production HTML put the module script before CSS; a post `transformIndexHtml` plugin reorders them.

---

## 6. Next Suggested Task

**Next task:** `o01-t06-light-theme-conformance`
**Context:** Bootstrap and CSP are in place. Do not reintroduce theme or `dir` logic in `providers.tsx`. t06 migrates light-theme screen CSS to tokens; keep `lint:colors` / `lint:rtl` exceptions only for remaining `app/styles.css` until that migration.
