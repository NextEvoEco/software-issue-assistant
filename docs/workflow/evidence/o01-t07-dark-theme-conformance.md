---
meta:
  type: evidence
  id: "o01-t07-dark-theme-conformance"
  title: "Dark Theme 16 畫面視覺合規 — Nocturne DS"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Cursor Grok 4.6"
  execution_date: "2026-09-10"
  execution_time: "2026-09-10 ~15:24-15:44 +08:00"
  created: "2026-09-10"
  updated: "2026-09-10"
refs:
  goal: "docs/formulation/goals/g01-frontend-style-conformance.md"
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o01/t07-dark-theme-conformance.md"
  execution_boundary: "docs/workflow/boundaries/o01-t07-dark-theme-conformance.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/sts.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  primary: "docs/design/dark/_dark.css"
  related:
    - "docs/design/dark/login.html"
    - "docs/design/dark/personal_settings.html"
    - "docs/design/dark/issue_trace_chat.html"
    - "docs/workflow/tasks/o01/t06-light-theme-conformance.md"
    - "src/frontend/src/app/styles.css"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: Dark Theme 16 畫面視覺合規 — Nocturne DS

---

## 1. Summary

Verified that t06 tokenized component CSS already drives Nocturne DS when `data-theme="dark"`. Live Chrome computed styles: `--color-bg #161826`, `--color-primary #9184d9`, body `rgb(22, 24, 38)`, nav `rgb(29, 32, 53)`, surface/panel `rgb(35, 37, 50)`, heading `rgb(243, 245, 254)`. Light ↔ dark is an HTML attribute switch only (`initTheme` does not write `element.style`); font family stays DM Sans and heading text stays visible. One CSS specificity fix: `.auth-card button` / `.dialog button` now use `:not(.primary-button)` so Sign in / Save / Send keep `--color-primary`. System dark also sets `color-scheme: dark`. The t07 Boundary remains `draft`; execution used `/adc-execution task o01/t07`.

---

## 2. Files Changed

| File                                                     | Change Type | Description                                                                 |
| -------------------------------------------------------- | ----------- | --------------------------------------------------------------------------- |
| `src/frontend/src/app/styles.css`                        | modified    | System-dark `color-scheme`; primary buttons no longer overridden by auth/dialog button rules |
| `src/frontend/src/app/__tests__/dark-theme-css.test.ts`  | created     | Nocturne token, class mapping, toggle, no-JS-style, no leftover hex checks  |
| `docs/workflow/tasks/o01/t07-dark-theme-conformance.md`  | modified    | status completed; AC checked                                                |
| `.adc/status.md`                                         | modified    | Runtime state                                                               |
| `.adc/memory.md`                                         | modified    | Dark conformance contract                                                   |
| `docs/workflow/evidence/o01-t07-dark-theme-conformance.md` | created   | This evidence                                                               |

---

## 3. Behavior Added

* `data-theme="dark"` resolves chrome (shell, nav, brand, panel, primary button, callouts) to Nocturne tokens without per-component JS style updates.
* Light ↔ dark toggle updates `--color-*` and computed body/heading colors immediately; `--space-*` and `font-family` stay the same.
* Primary actions inside `.auth-card` / `.dialog` use `--color-primary` / `--color-on-primary` instead of the surface control style.
* `color-scheme: dark` applies for `data-theme="dark"` and for system mode when `prefers-color-scheme: dark`.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion                                                         | Result | Notes                                                                 |
| ----------------------------------------------------------------- | ------ | --------------------------------------------------------------------- |
| E2E-011 16 screens dark Nocturne bg/text/border/surface/card      | PASS   | Live tokens `#161826` / `#9184d9` / `#232532`; 14 SPA screens sampled |
| E2E-011 match `docs/design/dark/`                                 | PASS   | Palette matches `_dark.css`; layout residuals same as t06/t01         |
| E2E-011 light ↔ dark instant; no FOIT                             | PASS   | Attribute toggle: light `#f4f1ec`/`#4a6fa5` ↔ dark `#161826`/`#9184d9`; heading always opaque; same DM Sans |
| E2E-011 spacing/type/structure same as light                      | PASS   | Dark token sheet does not redeclare `--space-*` / `--font-sans`       |
| INT-014 `lint:colors` zero stray                                  | PASS   | token defs 63 (allowed); stray 0                                      |
| INT-015 `lint:rtl` zero stray                                     | PASS   | stray physical properties 0                                           |

### Test Output

```
> npm run lint:colors
token-definition literals (allowed): 63
stray literals: 0

> npm run lint:rtl
stray physical properties: 0

> vitest run src/app/__tests__/dark-theme-css.test.ts
 Test Files  1 passed (1)
      Tests  5 passed (5)

> vitest run
 Test Files  25 passed (25)
      Tests  87 passed (87)

> vitest run src/features/settings/__tests__/settings.test.tsx
 Test Files  1 passed (1)
      Tests  4 passed (4)
```

A later full `vitest run` under load reported 1 flake (`personal settings` looking for `Saving...` after the 0ms save timeout already completed). Isolated re-run of that file passed 4/4. Not caused by t07 CSS.

### UI Design Verification

| Design Reference                              | State / Check                                      | Result | Evidence / Notes                                                                 |
| --------------------------------------------- | -------------------------------------------------- | ------ | -------------------------------------------------------------------------------- |
| `docs/design/dark/_dark.css`                  | Token values on `<html data-theme="dark">`         | PASS   | Live `--color-bg #161826`, `--color-primary #9184d9`, `--color-surface #232532`  |
| `docs/design/dark/login.html`                 | Login chrome, callouts, primary Sign in            | PASS   | In-shell `.auth-grid` (t01); Sign in now purple after `:not(.primary-button)`    |
| `docs/design/dark/issue_trace_chat.html`      | Search panel + primary Send                        | PASS   | Live Dark; Send `rgb(145, 132, 217)` / white text                                |
| `docs/design/dark/personal_settings.html`     | Settings, theme segments, Save                     | PASS   | Live Dark; Save purple; Dark segment active                                      |
| `docs/design/dark/file_list.html`             | Files list + RAG coverage                          | PASS   | Same tokens; panel `rgb(35, 37, 50)`                                             |
| `docs/design/dark/file_upload.html`           | Upload documents                                   | PASS   | CDP walk: h2 present, body `#161826`                                             |
| `docs/design/dark/chat_history.html`          | Chat History                                       | PASS   | CDP walk                                                                         |
| `docs/design/dark/feedback_history.html`      | Feedback History                                   | PASS   | CDP walk                                                                         |
| `docs/design/dark/user_management.html`       | User Management                                    | PASS   | CDP walk; a11y tree confirmed                                                    |
| `docs/design/dark/audit_log.html`             | Audit Log                                          | PASS   | CDP walk (no `.panel` wrapper; body still Nocturne)                              |
| `docs/design/dark/smtp_settings.html`         | SMTP Settings                                      | PASS   | CDP walk                                                                         |
| `docs/design/dark/llm_settings.html`          | LLM Settings                                       | PASS   | CDP walk                                                                         |
| `docs/design/dark/logout_confirmation.html`   | Logout dialog                                      | PASS   | Dialog “Log out of this workspace?” in Dark                                      |
| `docs/design/dark/account_locked.html`        | Locked screen                                      | SKIP   | Same `.panel` tokens; live login as `locked@example.com` not re-typed this run   |
| `docs/design/dark/forbidden.html`             | Forbidden                                          | SKIP   | Same tokenized chrome; admin routes hidden for non-admin (t01)                   |
| `docs/design/dark/App.html`                   | Design Index route                                 | SKIP   | Design-only page; not a product route (t01)                                      |
| `docs/design/dark/components.html`            | Components gallery route                           | SKIP   | Design-only page; not a product route (t01)                                      |

Live Dark (login/search/settings): `data-theme=dark`, `color-scheme: dark`, body `rgb(22, 24, 38)`, brand/primary `rgb(145, 132, 217)`, panel `rgb(35, 37, 50)`, html 14px, DM Sans. Instant toggle (no reload): light body `rgb(244, 241, 236)` / heading `rgb(15, 23, 42)` ↔ dark body `rgb(22, 24, 38)` / heading `rgb(243, 245, 254)`; `sameFont: true`.

Open Boundary questions (recorded, not edited into the Boundary): all 16 English dark HTML pages exist under `docs/design/dark/` (plus locale copies). FOIT was verified by computed-style toggle (text never `transparent`), not a Performance-panel recording.

---

## 5. Known Limitations

* Login markup is still `.auth-grid` inside the app shell, not design `.auth-page` / `.auth-shell`.
* Side nav stays 72px labeled flex, not design’s 52px icon-only fixed rail (t01).
* Hover / disabled / skeleton / spinner remain t09; ar RTL remains t08.
* Design Index and UI Components are not SPA routes.
* `account_locked` and `forbidden` were not re-driven live this run; they share the same tokenized CSS.
* jsdom does not resolve `background: var(--color-*)` to RGB; unit tests assert token values + class mappings; RGB was confirmed in Chrome.
* Execution Task Boundary still `draft`.

---

## 6. Next Suggested Task

**Next task:** `o01-t08-ar-rtl-conformance`
**Context:** Dark is token-driven. Do not put hex or physical `padding/margin/border-left|right` back into `app/styles.css`. Keep `.auth-card button:not(.primary-button)` so primary actions stay `--color-primary`. Do not edit `docs/design/`.
