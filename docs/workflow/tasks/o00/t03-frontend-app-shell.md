---
meta:
  type: task
  id: "o00-t03-frontend-app-shell"
  title: "Frontend application shell"
  track: "requirement"
  status: "completed"
  complexity: "M"
  estimated_duration: "2-3 days"
  source: "o00 task plan"
  author: human user
  generate: AI Model
  created: "2026-09-02"
  updated: "2026-09-02"
  owner_role: "software-engineer"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  execution_boundary: "docs/workflow/boundaries/o00-t03-frontend-app-shell.md"
  evidence: "docs/workflow/evidence/o00-t03-frontend-app-shell.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/ui-components.md"
    - "docs/design/components.html"
relations:
  depends_on: []
  supersedes: []
  superseded_by: null
---

# Task: Frontend application shell

> Implementation Task. Its Execution Task Boundary is separate from all specification Boundaries.

---

## 1. Purpose

After this task, a React + TypeScript SPA shell exists with routing, authenticated-route state,
navigation, language (incl. Arabic RTL) and theme application, conversation-context ownership,
and design-system alignment — the frame every feature screen mounts into.

---

## 2. Boundary

### In Scope

* SPA bootstrap, router, authenticated vs public route gating, app navigation (CAS-MOD-001).
* Design tokens/shared primitives from `docs/design/ui-components.md` and `components.html`.
* Language switching for the 9 locales with RTL for Arabic; light/dark/system theme application
  (FR-SETTINGS-004, FR-SETTINGS-005 application layer).
* Frontend conversation-context ownership scaffold (FR-SEARCH-008).

### Out of Scope

* Feature screens themselves (owned by feature tasks) and backend logic.
* Settings persistence of preferences (t11) — this task applies them at runtime.

---

## 3. Must / Must Not

### Must

* React + TypeScript SPA, no SSR (CAS-CON-001).
* Role-derived UI availability is affordance only; never a substitute for backend authz (CAS-MOD-001).

### Must Not

* Bypass backend authorization or hold hidden mutable domain state across feature modules.

## 4. Inputs

| Artifact | Source |
| -------- | ------ |
| UI contract | docs/design/ui-components.md, docs/design/components.html |
| Shell architecture | docs/specs/cas.md (CAS-MOD-001, CAS-MOD-002) |
| Objective + plan | docs/workflow/tasks/o00/plan.md |

## 5. Outputs

| Artifact | Path |
| -------- | ---- |
| Frontend shell | src/frontend/src/app/ (router, shell, theme, i18n) |
| Test code | src/frontend/src/app/__tests__/shell.test.tsx |
| Execution Task Boundary | docs/workflow/boundaries/o00-t03-frontend-app-shell.md |
| Evidence | docs/workflow/evidence/o00-t03-frontend-app-shell.md |

## 6. Acceptance Criteria

* [ ] SPA renders shell + navigation; public/authenticated routes gate correctly.
* [ ] Language switch applies across all 9 locales; Arabic renders RTL.
* [ ] Light/dark/system theme applies app-wide and follows OS in system mode.
* [ ] Shared components match `docs/design/ui-components.md`.

## 7. Test Plan

```
cd src/frontend && npm test -- shell.test.tsx
```

## 8. Notes

Feature tasks mount their screens into this shell and consume its i18n/theme/context providers.
