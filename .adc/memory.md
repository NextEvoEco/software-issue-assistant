# Execution Memory

This file stores durable, non-obvious facts that should survive across sessions.

Use it for information that is important to remember but does not belong in `status.md`, a task file, or an evidence file.

---

## When To Write Here

Add an entry when you discover:

- a confirmed constraint that is easy to forget
- a recurring caveat
- a repository behavior not obvious from filenames alone
- a handoff note useful to future AI sessions
- a durable UI design decision or approved deviation not obvious from `docs/design/`

Do not use this file for:

- current task progress
- general project overview that belongs in context files
- implementation evidence that belongs in evidence artifacts

---

## Entry Format

Add new entries at the top using this structure:

```text
## YYYY-MM-DD - Short Title

- Type: constraint | caveat | handoff | decision | other
- Scope: {what part of the project this affects}
- Detail: {the durable fact}
- Source: {how this was learned}
```

---

## Entries

## 2026-08-31 - Objective And Full Spec Chain Confirmed Without Formal Review

- Type: decision
- Scope: `o00-software-issue-assistant-product-baseline` Objective and its downstream SRS, SDS,
  STS, CAS, CIS, CSS specifications and Boundaries
- Detail: All seven artifacts were still `status: draft` (Objective unconfirmed) while
  `.adc/status.md` incorrectly labeled the Objective "approved". Rather than running
  `/adc-review` on each of the 7 artifacts individually, the human user explicitly instructed
  marking all of them confirmed directly so `/adc-plan task` could proceed. Status/confirmation
  fields were updated in the Objective, the six `docs/specs/*.md` files, and the six
  `docs/workflow/boundaries/*-b00-*.md` Boundary files. Content of the artifacts was not
  otherwise changed. Future sessions should not assume `/adc-review` was ever run on these
  artifacts even though they are marked confirmed.
- Source: user instruction

## 2026-08-10 - Specification Requirements Baseline Has Two Routes

- Type: decision
- Scope: Specification Phase, downstream generation, planning, impact analysis, and traceability
- Detail: The front of Specification Phase selects exactly one requirements baseline route:
  consolidated SRS (`srs`) owned by System Analyst, or the complete role-split set owned by
  Requirements Facilitator (Functional Requirements / `FR-*`), Technical Architect
  (Non-Functional Requirements / `NFR-*`), and Product Manager (Business Analysis / `BA-*`).
  SDS, STS, task planning, impact analysis, and RTM must preserve the selected route and
  must not mix SRS with role-split artifacts.
- Source: user clarification

## 2026-07-29 - Technical Track Uses Objective-Style Paths

- Type: constraint
- Scope: goal, intent, interview, objective, and task artifacts
- Detail: Technical-track artifacts do not use a separate ID prefix. They use standard
  Objective-style `o{NN}` paths for goal, intent, interview, objective, and any Phase 3
  task artifacts under `docs/workflow/tasks/o{NN}/`. The technical track is identified by
  metadata (`track: technical`), owner role, references, and content boundary. The
  Technical Architect role and `.adc/skills/interview/engineering.md` own the rules. If a
  requirement-track interview surfaces a technical concern, branch off the next technical
  `o{NN}` Objective rather than resolving architecture questions inside the requirement
  interview, and cross-reference both artifacts.
- Source: user instruction

## 2026-07-29 - UI Design Source Of Truth

- Type: constraint
- Scope: UI planning, implementation, review, and verification
- Detail: For UI-related work, read `docs/design/README.md` and the relevant screen files in `docs/design/`. Treat them as the implementation contract unless an objective or task explicitly records an approved deviation.
- Source: user instruction

## 2026-08-10 - Interview Stages Split By Baseline Responsibility

- Type: decision
- Scope: interview dispatch, technical roles, specification generation, review, and loops
- Detail: The role-split specification interviews use `sba`, `sfr`, and `snfr`. The former
  technical stage is split into `engineering`, which initializes confirmed
  `docs/engineering/` context on a technical `o{NN}` Objective, and `snfr`, which clarifies measurable
  role-split Non-Functional Requirements. SRS remains a separate consolidated route. Task and
  test loops must select exactly one complete baseline route and must not mix SRS with SBA/SFR/SNFR.
- Source: user clarification
