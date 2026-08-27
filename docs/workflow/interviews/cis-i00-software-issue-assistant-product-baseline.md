---
meta:
  type: interview
  id: "cis-i00-software-issue-assistant-product-baseline"
  title: "CIS Boundary Clarification: Software Issue Assistant Product Baseline"
  category: "interview-cis"
  target: "boundary"
  requirements_baseline: "srs"
  track: "technical"
  status: "clarified"
  source: "cis boundary + sds + cas + existing cis draft"
  author: human user
  generate: AI Model
  created: "2026-08-27"
  updated: "2026-08-27"
  owner_role: "implementation-analyst"
refs:
  target: "docs/workflow/boundaries/cis-b00-software-issue-assistant-product-baseline.md"
  boundary: "docs/workflow/boundaries/cis-b00-software-issue-assistant-product-baseline.md"
  primary: "docs/specs/sds.md"
  related:
    - "docs/specs/cis.md"
    - "docs/specs/cas.md"
    - "docs/specs/srs.md"
    - "docs/workflow/boundaries/sds-b00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/boundaries/cas-b00-software-issue-assistant-product-baseline.md"
relations:
  supersedes: []
  superseded_by: null
---

# Interview: CIS Boundary Clarification — Software Issue Assistant Product Baseline

---

## 1. Goal Of This Interview

> What uncertainty is this interview trying to remove?

Clarify whether the existing draft `docs/specs/cis.md` (generated from `docs/specs/sds.md` and
`docs/specs/cas.md` under
`docs/workflow/boundaries/cis-b00-software-issue-assistant-product-baseline.md`) has any
unresolved conceptual-scope, traceability, or coverage gaps before the CIS Boundary and CIS are
treated as ready for revision or handoff toward CSS.

---

## 2. Context

> What does the interviewer need to know before asking questions?

- The CIS Boundary (`cis-b00-...`) and a full draft CIS (`docs/specs/cis.md`, 12 `DC-*` items)
  already exist, generated from the approved SDS and CAS.
- All 12 CIS Trace IDs in `docs/specs/cis.md` match the Boundary's expected list exactly and
  are embedded in the document body.
- A forward-traceability check found: all 20 CAS Trace IDs are referenced by at least one
  `DC-*` item; 26 SDS Trace IDs are referenced, with exactly one SDS Trace ID never cited —
  `SDS-CMP-004` ("Personal settings component").
- The CIS Boundary's §2 In Scope explicitly lists seven conceptual categories: foundation,
  identity/access, file/evidence, search/answer, feedback/enrichment, UI/state, and operations.
  "Settings" is not named as its own category, and no `DC-*` item, nor the Boundary text,
  mentions Settings, display name, avatar, language, or theme anywhere.
- By contrast, SRS `FR-SETTINGS-001` through `FR-SETTINGS-007` and SDS `SDS-CMP-004` already
  establish Settings as a full product feature area with upstream design coverage, and CAS
  `CAS-MOD-001` / `CAS-MOD-002` already assign it architectural module boundaries — so this
  differs from the previously confirmed intentional exceptions (`BA-SCOPE-001` in the SDS
  interview, and the engineering-scaffold gap in the CAS interview), which were process/status
  facts rather than an uncovered product feature.

---

## 3. Questions And Answers

### Q1: Should the missing Settings conceptual-implementation coverage be treated as a gap to fix, or as intentionally folded into `DC-UI-001`?

**Question:** No `DC-*` item covers `SDS-CMP-004` (Personal settings: display name, avatar,
language, theme, dirty-state, privacy), and the CIS Boundary's In Scope list omits "Settings"
entirely. Should this be recorded as a gap — recommending a new `DC-SETTINGS-001` item and a
Boundary update — or is Settings guidance intentionally already covered by the general
`DC-UI-001` (UI state, design contract, accessibility) item and needs no dedicated item?

**Reason:** Settings is a complete product feature area with existing SDS and CAS coverage,
unlike the prior confirmed exceptions which were process/status facts. Treating a missing
feature area as equivalent to those prior exceptions would risk silently dropping Settings from
downstream CSS/implementation guidance.

**Answer:** Record this as a confirmed gap, not an intentional exclusion. Recommend adding a
new `DC-SETTINGS-001` item to `docs/specs/cis.md`, tracing to `SDS-CMP-004`, `CAS-MOD-001`,
`CAS-MOD-002`, and the relevant `FR-SETTINGS-*` SRS IDs, and updating the CIS Boundary's §2 In
Scope and §6.1 Expected Trace IDs to include it. This interview does not create the item itself
(interviews only clarify); the actual CIS/Boundary edit is deferred to the next CIS
revision/regeneration step.

**Answered by:** user

**Status:** answered

---

## 4. Confirmed Facts

- The draft `docs/specs/cis.md` and its Boundary are otherwise accepted as covering foundation,
  identity/access, file/evidence, search/answer, feedback/enrichment, general UI/state, and
  operations at the conceptual implementation level; all 12 existing Trace IDs match between
  CIS and its Boundary, and all cited SDS/CAS references are valid.
- A coverage gap is confirmed: `SDS-CMP-004` (Personal settings component) has no corresponding
  `DC-*` item, and "Settings" is absent from the CIS Boundary's In Scope list. This is
  confirmed as an unintentional omission, not an accepted exception.
- Next step: the CIS Boundary must be revised to add "Settings" to §2 In Scope and a
  `DC-SETTINGS-001` entry to §6.1 Expected Trace IDs, and `docs/specs/cis.md` must be
  regenerated or revised to add the corresponding `DC-SETTINGS-001` item (tracing to
  `SDS-CMP-004`, `CAS-MOD-001`, `CAS-MOD-002`, and `FR-SETTINGS-001` through `FR-SETTINGS-007`).
  Neither edit was made by this interview.

---

## 5. Remaining Unknowns

- None regarding whether the gap exists or should be fixed. The only remaining step is
  mechanical: performing the CIS Boundary revision and CIS regeneration to add
  `DC-SETTINGS-001`.

---

## 6. Outcome

> What can happen next?

**Result:** ready_for_boundary

The CIS Boundary needs one confirmed revision — adding "Settings" to §2 In Scope and
`DC-SETTINGS-001` to §6.1 Expected Trace IDs — before `docs/specs/cis.md` is regenerated or
revised to add the corresponding item. All other CIS content and traceability were reviewed and
found sound. Next recommended action: revise `docs/workflow/boundaries/cis-b00-...md` per the
Confirmed Facts above, then regenerate/revise `docs/specs/cis.md` via
`.adc/skills/generate/cis.md`, then run `/adc-review cis`.

---

## 7. Notes

This interview did not modify `docs/specs/cis.md` or the CIS Boundary — per
`.adc/skills/interview/cis.md`, an interview record only clarifies; it does not generate or
revise CIS itself. The Settings coverage gap should be treated as blocking for a complete CIS,
distinct from the previously confirmed non-blocking exceptions in the SDS and CAS interviews
(`BA-SCOPE-001`, engineering-scaffold status). If a future CIS review disagrees with adding
`DC-SETTINGS-001`, this interview record should be superseded rather than silently overridden.
