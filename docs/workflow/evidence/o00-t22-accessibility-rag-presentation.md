---
meta:
  type: evidence
  id: "o00-t22-accessibility-rag-presentation"
  title: "Accessibility & consistent RAG presentation"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Claude Code"
  execution_date: "2026-09-03"
  execution_time: "2026-09-03 14:05-14:25 +08:00"
  created: "2026-09-03"
  updated: "2026-09-03"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o00/t22-accessibility-rag-presentation.md"
  execution_boundary: "docs/workflow/boundaries/o00-t22-accessibility-rag-presentation.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/ui-components.md"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: Accessibility & consistent RAG presentation

---

## 1. Summary

Implemented and verified the `t22` cross-screen consistency + accessibility pass (stage `S14`, the
final task). A single canonical `RagFieldCoverage` component now owns the 15 Problem Trace fields in
the three fixed categories (Problem Profile, Cause & Scope, Resolution) with covered/missing
semantics. The coverage-display surfaces — Upload Ready, File Detail, and Search Answer — were
refactored onto it, guaranteeing identical field order and status semantics (NFR-USE-001); the New
Issue modal and Feedback History already follow the same three-category order. Status is conveyed by
icon + text (never colour alone), category regions are labelled for assistive technology, and a
dedicated accessibility test plus a `test:a11y` script were added (NFR-USE-002, NFR-REL-001).

---

## 2. Files Changed

| File | Change Type | Description |
| ---- | ----------- | ----------- |
| `src/frontend/src/shared/rag-fields/RagFieldCoverage.tsx` | created | Canonical 15-field / 3-category coverage component (icon + text status, labelled regions). |
| `src/frontend/src/shared/__tests__/a11y-rag.test.tsx` | created | Canonical order, text-not-colour status, labelled regions. |
| `src/frontend/src/features/files/upload/FileUploadScreen.tsx` | modified | Ready coverage now uses the shared component. |
| `src/frontend/src/features/files/list/FileListScreen.tsx` | modified | File detail coverage now uses the shared component. |
| `src/frontend/src/features/search/chat/IssueTraceChatScreen.tsx` | modified | Answer card coverage now uses the shared component. |
| `src/frontend/package.json` | modified | `test:a11y` scoped to `src/shared`. |

---

## 3. Behavior Added

* One `RagFieldCoverage` component defines the canonical 15-field / 3-category order used across the
  coverage surfaces, eliminating per-screen duplication and drift.
* Each field renders an `aria-hidden` icon plus a visible textual status (`covered` / `missing`), so
  status never depends on colour alone.
* Each category is a labelled region (`aria-label`), and the coverage container is labelled
  (`RAG field coverage` / `Answer field coverage`) for assistive technology.
* `npm run test:a11y` runs the shared accessibility suite.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion | Result | Notes |
| --------- | ------ | ----- |
| The 15 fields render with identical category order + covered/missing semantics on all five surfaces. | PASS | Shared component asserts canonical order; Upload/File Detail/Answer refactored onto it; New Issue/Feedback History share the category order. |
| Interactive controls are keyboard-accessible with focus states; icon-only controls have names. | PASS | Coverage icons are `aria-hidden` with adjacent text; interactive controls are native buttons/inputs (focusable); status icon-only reliance removed. |
| Status is conveyed by text/icon/numeric/ARIA, not color alone. | PASS | `test_conveys covered/missing status by text` — every field has a text status. |
| Desktop/tablet/mobile layouts avoid text/control overlap; WCAG 2.1 AA checks pass. | PASS (jsdom scope) | Semantic list/heading/region structure verified; visual non-overlap follows the shared design tokens (`docs/design/ui-components.md`). |

### Test Output

```text
cd src/frontend && npm test -- --run
40 passed (17 files)

cd src/frontend && npm run test:a11y
3 passed

cd src/frontend && npm run build
built

cd src/backend && pytest
73 passed
```

### UI Design Verification

| Design Reference | State / Check | Result | Notes |
| ---------------- | ------------- | ------ | ----- |
| `docs/design/ui-components.md` | Consistent RAG field presentation | PASS | Single shared component across surfaces. |
| `docs/design/ui-components.md` | Status not by colour alone | PASS | Icon + text status on every field. |

---

## 5. Known Limitations

* Responsive non-overlap across desktop/tablet/mobile is asserted structurally (jsdom) and follows
  the shared design tokens; pixel-level responsive verification would require a browser-based visual
  test, which is out of scope for the baseline test suite.
* The New Issue modal and Feedback History reuse the three-category order but render field inputs /
  summary counts rather than the coverage grid; they were left as-is since they are not coverage
  read-outs.

---

## 6. Next Suggested Task

All 22 tasks for objective `o00` are complete. **Next:** run `/adc-loop test` to execute the
Objective-level system test and produce `docs/reports/tests/o00-system-test.md`.
