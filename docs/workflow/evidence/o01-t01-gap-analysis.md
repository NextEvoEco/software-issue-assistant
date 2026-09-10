---
meta:
  type: evidence
  id: "o01-t01-gap-analysis"
  title: "Frontend Gap Analysis — frontend/src ↔ docs/design"
  track: "technical"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Cursor Grok 4.6"
  execution_date: "2026-09-10"
  execution_time: "2026-09-10 ~13:46-14:20 +08:00"
  created: "2026-09-10"
  updated: "2026-09-10"
refs:
  goal: "docs/formulation/goals/g01-frontend-style-conformance.md"
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o01/t01-gap-analysis.md"
  execution_boundary: "docs/workflow/boundaries/o01-t01-gap-analysis.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/sts.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  primary: "docs/workflow/tasks/o01/t01-gap-analysis.md"
  related:
    - "docs/reports/gap/o01-gap-analysis.md"
    - "docs/design/components.html"
    - "docs/design/dark/_dark.css"
    - "src/frontend/src/app/styles.css"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: Frontend Gap Analysis — frontend/src ↔ docs/design

---

## 1. Summary

Executed o01-t01 as a read-only analysis. Compared `src/frontend/src/` (actual path; specs often say `frontend/src/`) against `docs/design/components.html` and `docs/design/dark/_dark.css`. No frontend or design files were modified. The deliverable is `docs/reports/gap/o01-gap-analysis.md`, which records current CSS architecture (single global stylesheet, no tokens), scan counts (97 hex, 2 physical direction properties), font loading (DM Sans name-only, no woff2/CDN), missing ThemeManager/LocaleManager/FontLoader modules, a binding CSS architecture decision for t02 (global `shared/styles/tokens.css`), and an initTheme location recommendation for t03 (Vite entry top-level). The Execution Task Boundary file remains `status: draft`; this run proceeded because `/adc-execution task o01/t01` was invoked explicitly.

---

## 2. Files Changed

| File                                             | Change Type | Description                                                               |
| ------------------------------------------------ | ----------- | ------------------------------------------------------------------------- |
| `docs/reports/gap/o01-gap-analysis.md`           | created     | Gap analysis report with architecture and initTheme decisions             |
| `docs/workflow/evidence/o01-t01-gap-analysis.md` | created     | This evidence record                                                      |
| `.adc/status.md`                                 | modified    | Runtime state: t01 completed, next t02                                    |
| `.adc/memory.md`                                 | modified    | Durable t01 decisions (CSS architecture, initTheme, grep exception, path) |
| `docs/workflow/tasks/o01/t01-gap-analysis.md`    | modified    | Task status `pending` → `completed`                                       |

No files under `src/frontend/` or `docs/design/` were changed.

---

## 3. Behavior Added

* t02 has a written CSS architecture decision: global Token Repository at `src/frontend/src/shared/styles/tokens.css`; component CSS stays global; no CSS Modules/Tailwind for o01.
* t03 has a written initTheme placement recommendation: `initTheme()` in `shared/theme/`, first statement of `main.tsx`.
* Gap size is quantified (97 hex literals, 0 CSS custom properties, 2 physical direction properties, no font assets).

---

## 4. Test Results

This task has no executable test suite. Verification followed the task Test Plan (report completeness).

### Acceptance Criteria Verification

| Criterion                                                                   | Result | Notes                                                          |
| --------------------------------------------------------------------------- | ------ | -------------------------------------------------------------- |
| Report exists at `docs/reports/gap/o01-gap-analysis.md`                     | PASS   | Created this run                                               |
| Existing CSS architecture described (CSS Modules / global / Tailwind / mix) | PASS   | §1: single global `app/styles.css`; no Modules; no Tailwind    |
| Token usage (CSS Custom Properties present/absent; list if present)         | PASS   | §2: none present; full light catalogue listed as missing       |
| Hardcoded color estimate (hex/rgb occurrence count)                         | PASS   | §3: 97 hex, 0 rgb/hsl, 29 unique values                        |
| Physical direction properties                                               | PASS   | §4: `border-right` + `padding-left` (2 CAS matches)            |
| DM Sans current load method                                                 | PASS   | §5: font-family name only; no `@font-face`, woff2, or CDN      |
| ThemeManager / LocaleManager module status                                  | PASS   | §6: modules absent; stand-ins in `providers.tsx` documented    |
| **CSS architecture decision** for t02, with rationale                       | PASS   | §8: hybrid global `tokens.css` + existing global component CSS |
| **initTheme location recommendation**, with rationale                       | PASS   | §9: Vite entry top-level; inline script rejected as primary    |

### Test Output

```
Task test plan (non-executable):
1. Confirm docs/reports/gap/o01-gap-analysis.md exists
   -> PASS (file created)
2. Confirm report contains every §6 Acceptance Criteria item
   -> PASS (sections 1-9)
3. Confirm CSS architecture decision is explicit
   -> PASS (§8 Decision: hybrid global CSS; tokens.css path named)
4. Confirm initTheme location recommendation is recorded
   -> PASS (§9 Recommendation: Vite entry top-level)

Executable command: none (task Test Plan: 無 executable test)
Frontend source diff: empty (Must Not: 修改任何 frontend/src 或 docs/design)
```

### UI Design Verification

> Analysis task. Visual states were not implemented or screenshot-tested. Design files were read as the comparison baseline.

| Design Reference              | State / Check                               | Result | Evidence / Notes                                   |
| ----------------------------- | ------------------------------------------- | ------ | -------------------------------------------------- |
| `docs/design/components.html` | `:root` token catalogue vs frontend CSS     | PASS   | Used as light token baseline in gap report §2      |
| `docs/design/dark/_dark.css`  | Nocturne `:root` vs frontend dark overrides | PASS   | Frontend dark is `#111827`/`#f9fafb`, not Nocturne |
| `docs/design/App.html`        | Shell class vocabulary vs `AppShell`        | PASS   | Class/layout drift recorded in gap report §7       |
| `docs/design/README.md`       | Design index                                | SKIP   | File not present on this branch                    |

---

## 5. Known Limitations

* Execution Task Boundary `docs/workflow/boundaries/o01-t01-gap-analysis.md` is still `status: draft` / “not confirmed”. Open Questions in that file were answered in the gap report, not edited into the Boundary (execution must not modify the Boundary).
* `docs/engineering/*.md` still contain o00-era `Pending implementation` placeholders and do not describe the current `src/frontend/` tree. Analysis used live source + o01 specs, not those placeholders.
* Hex occurrence count is from search over `src/frontend/src/app/styles.css` (97 matches). Unique-value table is a manual consolidation of that scan.
* `html { font-size: 14px }` is recommended for `tokens.css` but is not listed in the t02 in-scope bullet list; t02 should include it or record a deviation.
* Locale identifier mismatch (`en-US` vs `en`) is recorded for t04; not resolved here.

---

## 6. Next Suggested Task

**Next task:** `o01-t02-token-repository` — Token Repository Foundation
**Context:** Read `docs/reports/gap/o01-gap-analysis.md` §8 before writing CSS. Create `src/frontend/src/shared/styles/tokens.css` and import it from `main.tsx` before `app/styles.css`. Do not migrate component hex in t02. Hex grep in t02 must except token **definitions**. Confirm the t01 Boundary/plan if the process still requires a formal confirmation signature; t01 execution already used the user `/adc-execution` command as authorization.
