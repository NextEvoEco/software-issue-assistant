---
meta:
  type: task
  id: "o00-t22-accessibility-rag-presentation"
  title: "Accessibility & consistent RAG presentation"
  track: "requirement"
  status: "completed"
  complexity: "M"
  estimated_duration: "3 days"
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
  execution_boundary: "docs/workflow/boundaries/o00-t22-accessibility-rag-presentation.md"
  evidence: "docs/workflow/evidence/o00-t22-accessibility-rag-presentation.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/ui-components.md"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t11-personal-settings.md"
    - "docs/workflow/tasks/o00/t14-file-list-detail-deletion.md"
    - "docs/workflow/tasks/o00/t17-structured-answer-trace.md"
    - "docs/workflow/tasks/o00/t20-new-issue-enrichment.md"
  supersedes: []
  superseded_by: null
---

# Task: Accessibility & consistent RAG presentation

> Implementation Task. Its Execution Task Boundary is separate from all specification Boundaries.

---

## 1. Purpose

After this task, the 15 Problem Trace fields present identically across Upload Ready, File Detail,
Search Answer, New Issue, and Feedback History, and the whole UI meets WCAG 2.1 AA — a cross-screen
verification and remediation pass over already-built feature screens (NFR-USE-001, NFR-USE-002,
CON-UI-001).

---

## 2. Boundary

### In Scope

* Consistent 15-field, 3-category order and covered/missing semantics across all five surfaces
  (NFR-USE-001).
* WCAG 2.1 AA: keyboard access, focus states, accessible names for icon-only controls, status not
  by color alone, responsive non-overlap on desktop/tablet/mobile (NFR-USE-002).
* Honest gap presentation consistency across surfaces (NFR-REL-001).

### Out of Scope

* Building the feature screens themselves (owned by t11/t13/t14/t17/t20) — this task audits and
  remediates cross-screen consistency and accessibility.

---

## 3. Must / Must Not

### Must

* Use identical category order and covered/missing semantics on all five surfaces (NFR-USE-001).
* Convey status via text/icon/numeric/ARIA, never color alone (NFR-USE-002).

### Must Not

* Redefine feature behavior owned by other tasks.

## 4. Inputs

| Artifact | Source |
| -------- | ------ |
| Usability requirements | docs/specs/srs.md (NFR-USE-001, NFR-USE-002, CON-UI-001) |
| Shared UI contract | docs/design/ui-components.md |
| Built screens | t11, t13, t14, t17, t20 outputs |

## 5. Outputs

| Artifact | Path |
| -------- | ---- |
| Shared RAG field presentation component + a11y fixes | src/frontend/src/shared/rag-fields/, cross-feature |
| Test code | src/frontend/src/shared/__tests__/a11y-rag.test.tsx |
| Execution Task Boundary | docs/workflow/boundaries/o00-t22-accessibility-rag-presentation.md |
| Evidence | docs/workflow/evidence/o00-t22-accessibility-rag-presentation.md |

## 6. Acceptance Criteria

* [x] The 15 fields render with identical category order + covered/missing semantics on all five surfaces.
* [x] Interactive controls are keyboard-accessible with focus states; icon-only controls have names.
* [x] Status is conveyed by text/icon/numeric/ARIA, not color alone.
* [x] Desktop/tablet/mobile layouts avoid text/control overlap; WCAG 2.1 AA checks pass.

## 7. Test Plan

```
cd src/frontend && npm test -- shared/a11y-rag
cd src/frontend && npm run test:a11y
```

## 8. Notes

Final cross-screen integration pass; depends on the feature screens being present.
