---
id: "interview-sba"
title: "Business Analysis Interview"
category: "interview"
version: "1.0"
ai_role: "product-manager"
supporting_roles:
  - "requirements-facilitator"
  - "system-analyst"
est_token_cost: 3000
depends_on:
  - ".adc/templates/workflow/interview.md"
  - ".adc/templates/formulation/intent.md"
  - ".adc/templates/formulation/objective.md"
  - ".adc/templates/specification/sba.md"
  - ".adc/roles/product-manager.md"
  - ".adc/roles/requirements-facilitator.md"
  - ".adc/roles/system-analyst.md"
outputs:
  - path: "docs/workflow/interviews/sba-i{NN}-{slug}.md"
    description: "Business analysis interview record"
---

# Skill: Business Analysis Interview

## Purpose

Clarify business analysis that feeds the role-split `sba` specification and downstream
requirements. The interview captures business rules, policy authority, and domain decisions;
it does not create the specification itself.

Business rules define domain policies, eligibility, permissions, calculations, limits,
exception handling, lifecycle states, approvals, compliance obligations, and operational
business decisions. They are not UI copy, implementation design, database schema, or test code.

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
7. Existing selected requirements baseline or SRS context when present
8. Domain, policy, legal, pricing, workflow, or support documents explicitly referenced
9. docs/design/ only when the rule affects user-facing workflow or UI states
```

---

## Steps

### 1. Resolve Context

- identify the Objective, source request, SBA Boundary, or selected requirements baseline this
  interview supports
- read existing related rules, requirements, constraints, and open questions
- identify the business owner or decision source when available

### 2. Ask Clarifying Questions

Ask only questions that materially affect business behavior.

#### Rule Scope And Authority

- What policy, domain decision, or business behavior must be defined?
- Who owns or approves the rule?
- Is the rule mandatory, configurable, temporary, regional, customer-specific, or optional?

#### Actors, Eligibility, And Permissions

- Which users, roles, organizations, accounts, records, or states does the rule apply to?
- What makes an actor or item eligible or ineligible?
- What permission, approval, or exception path is required?

#### Conditions, Calculations, And Limits

- What condition triggers the rule?
- What thresholds, formulas, ranking, priority, limits, quotas, dates, or time windows apply?
- How are rounding, conflicts, ties, missing data, or stale data handled?

#### Workflow States And Exceptions

- What states can the business object enter?
- Which transitions are allowed, blocked, reversible, or audited?
- What exception cases must be handled, escalated, or reported?

#### Compliance, Audit, And Communication

- Which legal, regulatory, contractual, or audit expectations shape the rule?
- What must be logged, retained, disclosed, approved, or explainable?
- What messages, notifications, or user-visible outcomes are required?

### 3. Separate Rule Types

- Keep domain policy and business behavior in this interview.
- If the discussion becomes performance, availability, security outcome, accessibility, or
  operational quality, branch or link to [snfr.md](snfr.md).
- If the discussion becomes architecture, storage, integration, algorithm, deployment, or
  implementation mechanism, branch or link to [engineering.md](engineering.md).
- If the discussion becomes abstract design, test strategy, source code, or task planning,
  defer it to the appropriate specification or implementation action.

### 4. Summarize And Confirm

- list confirmed business rules with source, owner, conditions, outcome, and exception handling
- list unresolved decisions, rule conflicts, and approval needs
- identify rules that must become BA requirements, constraints, or open questions in the
  selected baseline
- ask the user to confirm before writing the interview record

### 5. Write Interview Record

Create or update one interview record:

```text
docs/workflow/interviews/sba-i{NN}-{slug}.md
```

Use `.adc/templates/workflow/interview.md` and set:

- `meta.category` to `interview-sba`
- `meta.target` to `sba`
- `meta.track` to `requirement`
- `meta.owner_role` to `product-manager`
- `refs.target` to the supported Objective, SBA Boundary, or role-split baseline path

Do not create or revise SRS directly. Hand the confirmed Business Analysis interview to
`/adc-plan sba` or `/adc-generate sba`.

When a standalone business analysis artifact is required, hand the confirmed interview to
`/adc-generate sba`. Preserve the interview path and business-owner
traceability; do not add unresolved rules to the generated artifact as confirmed decisions.

---

## Outputs

| Artifact                                       | Purpose                            |
| ---------------------------------------------- | ---------------------------------- |
| `docs/workflow/interviews/sba-i{NN}-{slug}.md` | clarified business analysis record |

