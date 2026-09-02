---
meta:
  type: interview
  id: "css-i00-software-issue-assistant-product-baseline"
  title: "CSS Boundary Clarification: Software Issue Assistant Product Baseline"
  category: "interview-css"
  target: "boundary"
  requirements_baseline: "srs"
  track: "technical"
  status: "clarified"
  source: "css boundary + cas + cis + existing css draft"
  author: human user
  generate: AI Model
  created: "2026-08-27"
  updated: "2026-08-27"
  owner_role: "structure-designer"
refs:
  target: "docs/workflow/boundaries/css-b00-software-issue-assistant-product-baseline.md"
  boundary: "docs/workflow/boundaries/css-b00-software-issue-assistant-product-baseline.md"
  primary: "docs/specs/cis.md"
  related:
    - "docs/specs/css.md"
    - "docs/specs/cas.md"
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/workflow/interviews/cas-i00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/interviews/cis-i00-software-issue-assistant-product-baseline.md"
relations:
  supersedes: []
  superseded_by: null
---

# Interview: CSS Boundary Clarification — Software Issue Assistant Product Baseline

---

## 1. Goal Of This Interview

> What uncertainty is this interview trying to remove?

Clarify whether the existing draft `docs/specs/css.md` (generated from `docs/specs/cas.md` and
`docs/specs/cis.md` under
`docs/workflow/boundaries/css-b00-software-issue-assistant-product-baseline.md`) has any
unresolved structural-scope, traceability, or handoff-readiness gaps before the CSS Boundary
and CSS are treated as ready for revision or downstream STS/task work.

---

## 2. Context

> What does the interviewer need to know before asking questions?

- The CSS Boundary (`css-b00-...`) and a full draft CSS (`docs/specs/css.md`, 20 `PK-*`/`CL-*`/
  `FN-*`/`FL-*` items) already exist, generated from the approved CAS and the now-corrected CIS
  (which includes `DC-SETTINGS-001`, added earlier in this session).
- All 20 CSS Trace IDs in `docs/specs/css.md` match the Boundary's expected list exactly and
  are embedded in the document body.
- A forward-traceability check found: all 13 CIS `DC-*` IDs (including `DC-SETTINGS-001`) are
  referenced by at least one CSS structural item. However, 4 of CAS's 20 Trace IDs are never
  cited by any CSS item: `CAS-ARCH-001` (context overview / confirmed tech-stack boundary),
  `CAS-ARCH-003` (layered dependency direction), `CAS-CON-001` (technology stack constraint),
  and `CAS-ASSURE-001` (architecture verification criteria).
- Unlike the earlier SDS interview's `BA-SCOPE-001` exception (a pure delivery-scope/process
  policy with no structural counterpart at all), the user explicitly rejected treating these 4
  CAS IDs the same way: even though they are global/cross-cutting architecture principles
  rather than single-structure responsibilities, the user wants them traced from somewhere in
  CSS so that a future change to any of these 4 CAS items can be found via forward/backward
  trace search, instead of silently having no downstream CSS impact record.
- The CSS template (`.adc/templates/specification/css.md`) only carries `TRACE` fields on
  Section 3 structural elements (Packages/Classes/Functions/Files), not on Section 2's
  Structural Overview — so satisfying the user's requirement means adding these 4 CAS IDs to
  the `TRACE` block of existing, semantically appropriate structural items, not creating new
  structural items or modifying the Boundary's Expected Trace ID list.
- The Boundary's §7 Open Questions table has exactly one row, status `open`, matching the same
  pattern already confirmed non-blocking in the CAS and CIS interviews: repository source
  layout, manifests, and framework bootstrapping do not yet exist.

---

## 3. Questions And Answers

### Q1: Should the 4 unreferenced CAS IDs be treated as an intentional traceability exception (like `BA-SCOPE-001`), or must they be traced into existing CSS items?

**Question:** `CAS-ARCH-001`, `CAS-ARCH-003`, `CAS-CON-001`, and `CAS-ASSURE-001` are
global/cross-cutting architecture principles with no single obvious structural owner. Should
CSS leave them untraced as an accepted exception, or should they be added to the `TRACE` block
of existing structural items so downstream impact isn't lost when CAS changes?

**Reason:** These 4 IDs differ from the earlier accepted exceptions (`BA-SCOPE-001` in SDS,
engineering-scaffold status in CAS) in that they describe real architectural facts (confirmed
tech stack, layering direction, verification criteria) that CSS's structure already implicitly
embodies — the hierarchy in §2.3 mirrors the layering, and the src/frontend/backend roots mirror
the tech-stack boundary — but without an explicit citation, a future CAS change to these items
would not surface any CSS item to review.

**Answer:** Even for global/cross-cutting constraints, they must be traced into CSS so that
impact analysis doesn't miss downstream effects when the upstream CAS item changes. Do not
treat this the same as the `BA-SCOPE-001` exception.

**Answered by:** user

**Status:** answered

### Q2: Should the CSS Boundary's Open Question #1 (repository source layout not yet implemented) be confirmed as non-blocking, matching the CAS/CIS interviews?

**Question:** Should the recorded `open` Open Question be kept `open` but treated as an
expected, non-blocking scaffold-status note, consistent with the same judgment already
confirmed in the CAS and CIS Boundary interviews?

**Reason:** Same underlying fact pattern as the prior two interviews — no source code exists
yet, so this item will remain `open` by design until implementation begins.

**Answer:** Yes, confirmed — same treatment as the CAS and CIS interviews.

**Answered by:** user

**Status:** answered

---

## 4. Confirmed Facts

- The draft `docs/specs/css.md` and its Boundary are otherwise accepted as covering the CIS
  guidance (all 13 `DC-*` IDs including `DC-SETTINGS-001` referenced) within CAS's architecture
  guardrails; all 20 existing Trace IDs match between CSS and its Boundary.
- A traceability gap is confirmed for 4 CAS IDs never cited by any CSS item — **not** accepted
  as an exception. The user directed that even global/cross-cutting CAS principles must be
  traced into CSS structural items, to keep future CAS-change impact analysis complete.
- Recommended remediation (deferred to the next CSS revision, not performed by this interview):
  add these CAS IDs to the `TRACE` block of the following existing CSS items, chosen because
  each item's stated responsibility already reflects the corresponding CAS principle — no new
  structural item and no Boundary Expected-Trace-ID change is required, since these are
  additions to existing items' upstream citations, not new structural responsibilities:
  - `PK-FE-001` (Frontend application shell package): add `CAS-ARCH-001` (confirmed tech-stack
    boundary: React + TypeScript SPA) and `CAS-CON-001` (technology stack constraint).
  - `PK-BE-001` (Backend API package): add `CAS-ARCH-001` (FastAPI boundary), `CAS-ARCH-003`
    (layered dependency direction — this package's stated "must not contain domain workflow
    internals" rule is the structural enforcement point for that layering), and `CAS-CON-001`.
  - `FL-BE-002` (`src/backend/app/domain/`, planned backend domain root): add `CAS-ASSURE-001`
    (architecture verification criteria) — this item already traces `DC-OPS-001`
    (observability/verification-adjacent CIS guidance), making it the most fitting existing
    home for the assurance-criteria reference.
- The CSS Boundary's Open Question #1 (repository source layout not yet implemented) is
  confirmed as an **expected, non-blocking scaffold gap**, matching the CAS and CIS interviews
  — it stays `open` by design and does not block CSS from being considered ready for
  regeneration/revision or downstream STS work.

---

## 5. Remaining Unknowns

- None. Both the traceability gap's resolution and the Open Question's treatment are confirmed.
  The only remaining step is mechanical: adding the four CAS trace citations to the three named
  CSS items above.

---

## 6. Outcome

> What can happen next?

**Result:** ready_for_spec

No new CSS structural item or Boundary Expected-Trace-ID change is required — the fix is
confined to enriching existing items' `TRACE` blocks per the Confirmed Facts above. Next
recommended action: revise `docs/specs/css.md` directly (add the four CAS citations to
`PK-FE-001`, `PK-BE-001`, and `FL-BE-002`), then run `/adc-review css`.

---

## 7. Notes

This interview did not modify `docs/specs/css.md` or the CSS Boundary — per
`.adc/skills/interview/css.md`, an interview record only clarifies; it does not generate or
revise CSS itself. Unlike the CIS interview's gap (which required a Boundary revision because a
brand-new `DC-SETTINGS-001` ID had to be added to the Expected Trace ID list), this gap is
resolvable by revising `docs/specs/css.md` alone, since no new structural item ID is being
introduced. If a future CSS review disagrees with this remediation mapping, this interview
record should be superseded rather than silently overridden.
