---
id: "interview-snfr"
title: "Non-Functional Requirements Interview"
category: "interview"
version: "1.0"
ai_role: "technical-architect"
supporting_roles:
  - "requirements-facilitator"
  - "system-analyst"
est_token_cost: 3000
depends_on:
  - ".adc/templates/workflow/interview.md"
  - ".adc/templates/formulation/intent.md"
  - ".adc/templates/formulation/objective.md"
  - ".adc/templates/specification/snfr.md"
  - ".adc/roles/requirements-facilitator.md"
  - ".adc/roles/technical-architect.md"
outputs:
  - path: "docs/workflow/interviews/snfr-i{NN}-{slug}.md"
    description: "Non-functional requirements interview record"
---

# Skill: Non-Functional Requirements Interview

## Purpose

Clarify role-split Non-Functional Requirements that become measurable, traceable `NFR-*`
items in `docs/specs/snfr.md`. This is a requirement-track interview owned by the Technical
Architect; it must not resolve architecture choices that belong in the Engineering Baseline
Interview.

This interview defines required externally observable qualities such as performance,
availability, reliability, accessibility, privacy, security outcomes, compatibility,
localization, operational expectations, and cost limits. It does not decide implementation
mechanisms unless those mechanisms are already confirmed constraints.

---

## Question Recommendation Rule

Before every question, provide a **Recommendation**, the **Rationale** (why it is
recommended), and an **Impact Assessment** (scope, traceability, and next-step impact). The
recommendation is guidance only and must not be treated as the user's confirmation.

## Reading Order

```text
1. README.md
2. AGENTS.md
3. CLAUDE.md                    # optional
4. .adc/status.md
5. .adc/memory.md
6. Related Goal, Intent, Objective, and existing interview records
7. Existing SRS or complete role-split baseline when present
8. docs/design/README.md and relevant screens for UI, accessibility, or usability NFRs
9. docs/engineering/ only when a confirmed technical constraint is explicitly relevant
```

---

## Steps

### 1. Resolve Context

- identify the Goal, Intent, Objective, source request, or `snfr` Boundary this interview
  supports
- read existing `FR-*`, `NFR-*`, and `CON-*` items when SRS exists
- distinguish product-level quality requirements from technical implementation choices

### 2. Ask Clarifying Questions

Focus only on NFR categories that materially affect the current Objective.

#### Performance And Scale

- What response time, throughput, latency, startup time, concurrency, or resource limits matter?
- Which targets are release blockers, and which are aspirational goals?
- What data volume, user count, request rate, or growth assumption should the requirement use?

#### Availability, Reliability, And Recovery

- What availability, fault-tolerance, backup, recovery-time, or recovery-point expectations
  apply?
- What user-visible behavior is required during partial failure, timeout, or degraded service?
- What incidents or failure classes must be detectable or recoverable?

#### Security, Privacy, And Compliance Outcomes

- What user-facing security, privacy, confidentiality, audit, retention, or deletion outcomes
  are required?
- Which legal, contractual, or compliance obligations are confirmed?
- Which details are business requirements, and which require a technical or security review?

#### Accessibility, Usability, Localization, And Compatibility

- Which accessibility standard, usability expectation, language, region, device, browser, or
  operating-system support is required?
- Which UI states, interactions, or design references are authoritative?
- Which limitations are acceptable and must be documented?

#### Observability, Operations, And Support Outcomes

- What logs, metrics, audit events, support diagnostics, health checks, or alerts are required
  as observable outcomes?
- Who needs access to the operational information, and for what support scenario?
- What must be visible in evidence or test reports for acceptance?

#### Cost, Licensing, Portability, And Sustainability

- What cost ceiling, licensing constraint, hosting limit, portability requirement, or
  operational constraint must the system respect?
- Is the constraint mandatory for release, deferred, or only a preference?

### 3. Separate NFRs From Technical Decisions

- Keep measurable product requirements in this interview and mark them as future `NFR-*`
  candidates.
- If the discussion turns into architecture, stack, storage, integration, deployment,
  algorithm, or implementation mechanism, branch or link to [engineering.md](engineering.md).
- If the discussion defines policy, eligibility, approval, pricing, calculation, workflow, or
  domain rule, branch or link to [sba.md](sba.md).

### 4. Summarize And Confirm

- list confirmed NFR candidates with measurable acceptance targets
- list unresolved thresholds, assumptions, and review needs
- identify which NFRs require design, technical, legal, security, or operations review
- ask the user to confirm before writing the interview record

### 5. Write Interview Record

Create or update one interview record:

```text
docs/workflow/interviews/snfr-i{NN}-{slug}.md
```

Use `.adc/templates/workflow/interview.md` and set:

- `meta.category` to `interview-snfr`
- `meta.target` to `snfr`
- `meta.track` to `requirement`
- `meta.owner_role` to `technical-architect`
- `refs.target` to the supported Objective, `snfr` Boundary, or role-split baseline path

Do not create or revise SRS directly. Hand the confirmed NFR facts to `/adc-plan snfr` or
`/adc-generate snfr`; the completed role-split baseline is only complete when `sfr`, `snfr`,
and `sba` all exist for the same Objective.

---

## Outputs

| Artifact                                        | Purpose                               |
| ----------------------------------------------- | ------------------------------------- |
| `docs/workflow/interviews/snfr-i{NN}-{slug}.md` | clarified non-functional requirements |

