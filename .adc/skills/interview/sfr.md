---
id: "interview-sfr"
title: "Functional Requirements Interview"
category: "interview"
version: "1.0"
ai_role: "requirements-facilitator"
supporting_roles:
  - "product-manager"
est_token_cost: 2500
depends_on:
  - ".adc/templates/workflow/interview.md"
  - ".adc/templates/formulation/intent.md"
  - ".adc/templates/formulation/objective.md"
  - ".adc/templates/specification/sfr.md"
outputs:
  - path: "docs/formulation/intents/i{NN}-{slug}.md"
    description: "Requirement intent record"
  - path: "docs/workflow/interviews/i{NN}-{slug}.md"
    description: "Requirements interview record"
  - path: "docs/formulation/objectives/o{NN}-{slug}.md"
    description: "Objective draft or confirmed objective"
---

# Skill: Functional Requirements Interview

## Purpose

Clarify intent before planning and produce the inputs needed for objective definition.

---

## Question Recommendation Rule

Before every question, provide a **Recommendation**, the **Rationale** (why it is
recommended), and an **Impact Assessment** (scope, traceability, and next-step impact). The recommendation
is guidance only and must not be treated as the user's confirmation.

## Reading Order

```text
1. README.md
2. AGENTS.md
3. CLAUDE.md                    # optional
4. .adc/status.md
5. .adc/memory.md
6. Existing intent, objective, or context files as needed
7. `docs/design/README.md` and relevant screens for UI requests
```

---

## Steps

### 1. Capture The Request

- identify the user need
- preserve the original motivation

### 2. Ask Clarifying Questions

Focus on:

- goal
- scope
- constraints
- success criteria
- open questions
- whether existing UI design is authoritative or is itself being changed

### 3. Summarize

- separate confirmed facts from unresolved items
- ask the user to confirm the summary

### 3a. Detect Technical Concerns

If a question or answer turns out to be about technical architecture — stack, structure,
storage, integrations, deployment, implementation mechanism, or engineering tradeoff — rather
than a product requirement, do not resolve it in this interview. Branch to
[engineering.md](engineering.md): create the next technical `o{NN}` Objective alongside this
intent/interview, and cross-reference both. See that skill's numbering rules for how the round
number is chosen and how the two tracks stay linked.

Do not treat every non-functional concern as technical. If the concern is an externally
observable product quality requirement, such as performance target, availability expectation,
accessibility level, privacy outcome, support expectation, or compatibility requirement, branch
or link to [snfr.md](snfr.md) and keep it on the requirement track.

If the concern is a domain policy, eligibility rule, calculation, approval rule, exception
case, lifecycle state, compliance rule, or other business behavior, branch or link to
[sba.md](sba.md).

### 4. Write Artifacts

Create or update:

- an intent artifact
- an interview artifact
- an objective draft when clarification is sufficient

When the confirmed interview needs a standalone functional specification, hand it off to
`/adc-generate sfr`. Preserve the interview path in the generated
artifact's `refs.interview` and keep unresolved items out of the generated requirements.

Use `.adc/templates/workflow/interview.md` and set:

- `meta.category` to `interview-sfr`;
- `meta.target` to `sfr`;
- `meta.track` to `requirement`;
- `meta.owner_role` to `requirements-facilitator`.

---

## Outputs

| Artifact                                      | Purpose                                |
| --------------------------------------------- | -------------------------------------- |
| `docs/formulation/intents/i{NN}-{slug}.md`       | original request record                |
| `docs/workflow/interviews/i{NN}-{slug}.md`    | clarified interview record             |
| `docs/formulation/objectives/o{NN}-{slug}.md` | objective draft or confirmed objective |
