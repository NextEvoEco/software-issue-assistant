---
title: Specification Generation Rules
version: 1.0
extends: base.md
---

# Specification Generation Rules

> This file extends base.md with specification-specific rules.
> All base rules (BD, CN, TR, AR) apply with SPEC- prefix.

## BL: Requirements Baseline Route

- SPEC-BL-C01: Downstream Specification and Implementation work MUST select exactly one
  requirements baseline route: `srs` or `role-split`. The `split` and `merge` transformations
  may preserve both lineage forms, but they do not authorize downstream mixing.
- SPEC-BL-C02: The `srs` route MUST use `docs/specs/srs.md` as the sole requirements
  baseline and MUST NOT silently combine it with role-split outputs.
- SPEC-BL-C03: The `role-split` route MUST contain all three outputs:
  `docs/specs/sfr.md`, `docs/specs/snfr.md`,
  and `docs/specs/sba.md`.
- SPEC-BL-C04: SDS, STS, task planning, and traceability reports MUST preserve the selected
  baseline route and MUST NOT mix baseline artifacts from both routes.
- SPEC-BL-P01: Downstream generation MUST stop when the route is missing, incomplete, or
  ambiguous.

## BL: Baseline Transformations

- SPEC-BL-T01: `/adc-generate split` MUST read one complete SRS baseline and produce SBA, SFR,
  and SNFR with `requirements_baseline: role-split`; it MUST preserve the source SRS.
- SPEC-BL-T02: `/adc-generate merge` MUST read one complete SBA/SFR/SNFR baseline and produce
  SRS with `requirements_baseline: srs`; it MUST preserve all three source artifacts.
- SPEC-BL-T03: Transformations MUST preserve Objective refs, Boundary refs, source-to-output
  lineage, and existing Trace IDs. They MUST stop on missing, duplicate, conflicting, or
  unmapped requirements.
- SPEC-BL-T04: A transformation MUST NOT delete source artifacts or silently overwrite a
  confirmed output with a conflicting mapping.

## TR: Traceability (Spec Extensions)
> Trace identifiers and spec chain integrity

- SPEC-TR-C03: A Trace ID in a spec document MUST NOT reference an item that does not exist in the upstream document.
- SPEC-TR-P03: Each generated spec artifact MUST reference the Trace IDs permitted by its
  Boundary. A split or merge transformation MUST preserve every mapped source Trace ID and
  MUST NOT add unrelated IDs.

---

## ST: Structural Change
> Template structure and section integrity

- SPEC-ST-C01: Spec generation execution MUST NOT perform any modification to the template-defined section structure under any circumstance. The section structure is immutable and defined exclusively by the template.
- SPEC-ST-C02: Execution MUST NOT perform modification of template-defined section structure and logic changes within the same execution.
- SPEC-ST-C03: Execution MUST NOT introduce new sections, requirements, or acceptance criteria not defined in the template unless explicit permission has been declared.
- SPEC-ST-C04: Execution MUST NOT remove template-defined sections or existing requirement items unless explicit permission for behavior removal has been declared.
- SPEC-ST-C05: Each generated item or element in a spec document artifact MUST include all required declarative fields as specified by the template.
- SPEC-ST-C06: Structural elements and fields defined by the template MUST NOT be repurposed to embed behavior, logic, decision rules, or execution flow that is outside their designated semantic role.
