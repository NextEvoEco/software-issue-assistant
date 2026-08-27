---
meta:
  type: interview
  id: "sts-i00-software-issue-assistant-product-baseline"
  title: "STS Boundary Clarification: Software Issue Assistant Product Baseline"
  category: "interview-sts"
  target: "boundary"
  requirements_baseline: "srs"
  track: "requirement"
  status: "clarified"
  source: "sts boundary + srs + sds + cas + cis + css + existing sts draft"
  author: human user
  generate: AI Model
  created: "2026-08-27"
  updated: "2026-08-27"
  owner_role: "test-analyst"
refs:
  target: "docs/workflow/boundaries/sts-b00-software-issue-assistant-product-baseline.md"
  boundary: "docs/workflow/boundaries/sts-b00-software-issue-assistant-product-baseline.md"
  primary: "docs/specs/srs.md"
  related:
    - "docs/specs/sts.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/workflow/interviews/sds-i00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/interviews/cas-i00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/interviews/cis-i00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/interviews/css-i00-software-issue-assistant-product-baseline.md"
relations:
  supersedes: []
  superseded_by: null
---

# Interview: STS Boundary Clarification — Software Issue Assistant Product Baseline

---

## 1. Goal Of This Interview

> What uncertainty is this interview trying to remove?

Clarify whether the existing draft `docs/specs/sts.md` (generated from the complete
specification graph — SRS, SDS, CAS, CIS, CSS — under
`docs/workflow/boundaries/sts-b00-software-issue-assistant-product-baseline.md`) has any
unresolved coverage or traceability gaps before the STS Boundary and STS are treated as ready
for revision or downstream implementation task planning.

---

## 2. Context

> What does the interviewer need to know before asking questions?

- The STS Boundary (`sts-b00-...`) and a full draft STS (`docs/specs/sts.md`, 18 `STS-TC-*`
  test cases across Unit/Integration/E2E layers) already exist. All 18 STS Trace IDs match the
  Boundary's expected list exactly and are embedded in the document body.
- A full five-directional forward-traceability check (does at least one test case cite each
  upstream ID) was run against SRS, SDS, CAS, CIS, and CSS:
  - CSS: fully covered (20/20).
  - SRS: 7 uncovered — `NFR-PORT-001`, `CON-UI-001`, `FR-DATA-001`, `CON-STACK-001`,
    `FR-API-001`, `NFR-PERF-001`, `NFR-MAINT-001`.
  - SDS: 4 uncovered — `SDS-DES-001`, `SDS-DES-002`, `SDS-INT-003`, `SDS-OPS-001`.
  - CAS: 5 uncovered — `CAS-ARCH-001`, `CAS-ARCH-002`, `CAS-ARCH-003`, `CAS-CON-001`,
    `CAS-CON-004`.
  - CIS: 2 uncovered — `DC-FOUND-001`, `DC-FOUND-002`.
- Notably, `CAS-ARCH-001`, `CAS-ARCH-003`, and `CAS-CON-001` are the same three CAS IDs the
  user required to be traced into CSS in the CSS interview (`css-i00-...`), on the grounds that
  global/cross-cutting architecture principles must still be traced so future upstream changes
  surface downstream impact. They were fixed in CSS but remained uncited in STS.
- All 20 all CAS IDs and 13 CIS IDs are cited somewhere in STS already (only the specific 5
  CAS / 2 CIS IDs above are missing) — the gap is partial, not systemic.
- STS's existing Appendix A.3 ("Partial Trace and Exceptions") already documents one accepted
  exception, `BA-SCOPE-001`, on the grounds that it is a delivery-scope/process policy with no
  observable runtime behavior.

---

## 3. Questions And Answers

### Q1: Should the same "trace even global/cross-cutting items" policy from the CSS interview apply to all 18 gaps found in STS, with one proposed exception for `NFR-MAINT-001`?

**Question:** Should every uncovered SRS/SDS/CAS/CIS ID be traced into STS (matching the CSS
interview's precedent), except `NFR-MAINT-001` — which the interviewer proposes treating as an
accepted, Appendix-A-documented exception like `BA-SCOPE-001`, since it describes the SRS's own
traceability property (stable IDs, preserved refs) rather than an observable runtime behavior
that a test case could exercise?

**Reason:** Consistent policy application matters for change-impact analysis: silently leaving
architectural or interface-level upstream IDs untraced in STS means a future CAS/SDS/SRS change
to those IDs would not surface any test case to review, exactly the failure mode the user
already rejected in the CSS interview. `NFR-MAINT-001` is different in kind — it is a
documentation/process property about the specification chain itself, not a system behavior, so
it fits the same category as the already-accepted `BA-SCOPE-001` exception rather than needing
a test case.

**Answer:** Yes, confirmed. Apply the full-traceability policy to all gaps, with
`NFR-MAINT-001` handled as an Appendix A.3 documented exception alongside `BA-SCOPE-001`.

**Answered by:** user

**Status:** answered

---

## 4. Confirmed Facts

- The draft `docs/specs/sts.md` and its Boundary are otherwise accepted as covering Auth,
  Settings, Files, Search, Feedback, and cross-cutting concerns across Unit/Integration/E2E
  layers; all 18 existing Trace IDs match between STS and its Boundary, and CSS coverage is
  already complete (20/20).
- `NFR-MAINT-001` is confirmed as an accepted, documentation-level traceability exception —
  same treatment as `BA-SCOPE-001` — to be recorded in STS Appendix A.3 rather than requiring a
  dedicated test case.
- The remaining 17 gaps are confirmed as real coverage gaps requiring remediation, split into
  two remediation classes (deferred to the next STS revision, not performed by this interview):

  **Class 1 — enrich existing test cases' `TRACE` blocks (no new STS-TC ID, no Boundary Expected-Trace-ID change):**
  - `CON-UI-001` → add to `STS-TC-E2E-001`
  - `NFR-PERF-001` → add to `STS-TC-INT-003` and `STS-TC-INT-004`
  - `CAS-CON-004` → add to `STS-TC-INT-004`

  **Class 2 — add two new Integration test cases (requires a STS Boundary revision to add two
  new `STS-TC-INT-*` IDs to §6.1 Expected Trace IDs, since these are new structural test items,
  not enrichments of existing ones):**
  - `STS-TC-INT-007` — "Self-hosted, local-first infrastructure boundary integration spec":
    traces `NFR-PORT-001`, `CON-STACK-001`, `SDS-DES-002`, `SDS-OPS-001`, `CAS-ARCH-001`,
    `CAS-CON-001`, `DC-FOUND-002`. Verifies that core state stays local (SQLite, local file
    storage, local ChromaDB), external interactions go only through the OpenAI API and SMTP
    adapters, and no mandatory Redis/SSR/third-party mail SaaS dependency is introduced.
  - `STS-TC-INT-008` — "Layered architecture and API/data foundational boundary integration
    spec": traces `FR-API-001`, `FR-DATA-001`, `SDS-INT-003`, `SDS-DES-001`, `CAS-ARCH-002`,
    `CAS-ARCH-003`, `DC-FOUND-001`. Verifies that UI/API/domain/persistence/adapter layers
    respect dependency direction (upper layers depend on lower-layer contracts, not vice
    versa), backend API capabilities exist for the required domains, and the AI adapter
    boundary isolates provider-specific behavior from domain modules.
- Next step: the STS Boundary must be revised to add `STS-TC-INT-007` and `STS-TC-INT-008` to
  §6.1 Expected Trace IDs (and front matter `trace_ids.expected`), and `docs/specs/sts.md` must
  be revised to add the Class 1 trace enrichments and the two Class 2 test cases, plus extend
  Appendix A.3 to document the `NFR-MAINT-001` exception. Neither edit was made by this
  interview.

---

## 5. Remaining Unknowns

- None regarding whether gaps exist or how they should be classified. The only remaining step
  is mechanical: performing the STS Boundary revision and STS content revision described above.

---

## 6. Outcome

> What can happen next?

**Result:** ready_for_boundary

The STS Boundary needs one confirmed revision — adding `STS-TC-INT-007` and `STS-TC-INT-008` to
§6.1 Expected Trace IDs — before `docs/specs/sts.md` is regenerated or revised to add those two
items and the three Class 1 trace enrichments. Next recommended action: revise
`docs/workflow/boundaries/sts-b00-...md` per the Confirmed Facts above, then
regenerate/revise `docs/specs/sts.md`, then run `/adc-review sts`.

---

## 7. Notes

This interview did not modify `docs/specs/sts.md` or the STS Boundary — per
`.adc/skills/interview/sts.md`, an interview record only clarifies; it does not generate or
revise STS or test code itself. This is the third consecutive interview in this session
(after CIS and CSS) where a forward-traceability gap was found and the user directed full
remediation rather than accepting it as an exception — the only accepted exception pattern
remains process/documentation-level items (`BA-SCOPE-001`, and now `NFR-MAINT-001`) with no
observable runtime behavior. If a future STS review disagrees with this remediation mapping,
this interview record should be superseded rather than silently overridden.
