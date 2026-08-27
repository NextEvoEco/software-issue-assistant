---
meta:
  type: interview
  id: "sds-i00-software-issue-assistant-product-baseline"
  title: "SDS Boundary Clarification: Software Issue Assistant Product Baseline"
  category: "interview-sds"
  target: "boundary"
  requirements_baseline: "srs"
  track: "requirement"
  status: "clarified"
  source: "sds boundary + srs + existing sds draft"
  author: human user
  generate: AI Model
  created: "2026-08-27"
  updated: "2026-08-27"
  owner_role: "system-designer"
refs:
  target: "docs/workflow/boundaries/sds-b00-software-issue-assistant-product-baseline.md"
  boundary: "docs/workflow/boundaries/sds-b00-software-issue-assistant-product-baseline.md"
  primary: "docs/specs/srs.md"
  related:
    - "docs/specs/sds.md"
    - "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/boundaries/srs-b00-software-issue-assistant-product-baseline.md"
relations:
  supersedes: []
  superseded_by: null
---

# Interview: SDS Boundary Clarification — Software Issue Assistant Product Baseline

---

## 1. Goal Of This Interview

> What uncertainty is this interview trying to remove?

Clarify whether the existing draft `docs/specs/sds.md` (generated from `docs/specs/srs.md` under
`docs/workflow/boundaries/sds-b00-software-issue-assistant-product-baseline.md`) has any
unresolved design-scope, traceability, or acceptance gaps before the SDS Boundary and SDS are
treated as ready for review or downstream CAS/CIS/CSS/STS work.

---

## 2. Context

> What does the interviewer need to know before asking questions?

- The SDS Boundary (`sds-b00-...`) and a full draft SDS (`docs/specs/sds.md`, 27 `SDS-*` items)
  already exist, generated from the approved `srs` requirements baseline.
- The Boundary's Open Questions section already records no blocking unknowns
  ("SDS 可依目前 SRS baseline 產生 abstract design").
- A forward-traceability check (every SRS Trace ID referenced by at least one SDS item) found
  exactly one SRS Trace ID with no SDS reference: `BA-SCOPE-001` ("SRS 應涵蓋完整產品版本，
  phase splitting 延後到 task decomposition"). All other 58 SRS Trace IDs are referenced by at
  least one `SDS-*` item.
- The SDS Boundary's own traceability rule only requires each SDS design item to trace back to
  an SRS ID (design → SRS direction); it does not require every SRS ID to have a matching
  design item (SRS → design direction).

---

## 3. Questions And Answers

### Q1: Should `BA-SCOPE-001` (complete-baseline delivery scope rule) be given an explicit SDS trace reference, or is its absence from SDS acceptable?

**Question:** `BA-SCOPE-001` states that the SRS must cover the complete product version and
that phase splitting is deferred to task decomposition. No `SDS-*` item currently traces to it.
Should the SDS explicitly reference `BA-SCOPE-001` (e.g., in Appendix A), or is it acceptable
that this business rule has no corresponding abstract design item?

**Reason:** `BA-SCOPE-001` is a delivery-scope/process policy, not a system behavior or
architectural concept, so it is unclear whether SDS review would treat its absence as a
completeness gap.

**Answer:** Keep the current state as-is; no SDS or Boundary content change. Recorded here as
an intentionally accepted traceability exception so a future SDS review does not misread it as
an unnoticed omission.

**Answered by:** user

**Status:** answered

---

## 4. Confirmed Facts

- The draft `docs/specs/sds.md` and `docs/workflow/boundaries/sds-b00-software-issue-assistant-product-baseline.md`
  are accepted as covering the full `srs` requirements baseline at the abstract design level.
- `BA-SCOPE-001` is confirmed as an intentional traceability exception: it is a delivery-scope
  policy (complete product version, phase splitting deferred to task decomposition), not a
  system behavior, and does not require a corresponding `SDS-*` design item. No SDS or Boundary
  edit is needed for this.
- All other 58 SRS Trace IDs (`FR-*`, `NFR-*`, remaining `BA-*`, `CON-*`) are confirmed as
  referenced by at least one `SDS-*` item in the current draft.

---

## 5. Remaining Unknowns

- None.

---

## 6. Outcome

> What can happen next?

**Result:** ready_for_spec

The SDS Boundary and the existing `docs/specs/sds.md` draft are clarified and contain no
blocking scope, traceability, or acceptance gaps. The one identified traceability observation
(`BA-SCOPE-001`) is confirmed as an accepted, intentional exception and requires no edit. Next
recommended action: proceed to `/adc-review sds` (or regenerate via
`.adc/skills/generate/sds.md` only if further SRS changes occur).

---

## 7. Notes

This interview did not modify `docs/specs/sds.md` or the SDS Boundary — per
`.adc/skills/interview/sds.md`, an interview record only clarifies; it does not generate or
revise the SDS itself. If a future SDS review disagrees with the `BA-SCOPE-001` exception, this
interview record should be superseded rather than silently overridden.
