---
id: "interview-objective"
title: "Interview Objective"
category: "interview"
version: "1.0"
ai_role: "product-manager"
est_token_cost: 2500
depends_on:
  - ".adc/templates/formulation/objective.md"
  - ".adc/templates/workflow/interview.md"
  - ".adc/roles/product-manager.md"
  - "docs/formulation/intents/"
  - "docs/design/"
  - "docs/engineering/"
outputs:
  - path: "docs/workflow/interviews/i{NN}-{slug}.md"
    description: "Objective clarification interview record"
---

# Interview Objective

## 1. Purpose

Clarify a goal, intent, interview result, or imported source until it is ready to become the single objective for one artifact chain.

This skill asks only the questions needed to define objective scope, constraints, success criteria, open questions, and confirmation state. It does not create tasks, specifications, source code, test code, or evidence.
The objective must belong to exactly one goal and one intent: one goal -> one intent -> one objective.
It is the final Clarification Phase artifact and provides the upstream delivery boundary for each
specification Boundary: SRS, SDS, STS, CAS, CIS, and CSS.

---

## 2. Inputs

### 2.1 Syntax

```bash
/adc-interview objective [--source <path-or-text>] [--intent <intent-path>] [--id <objective-id>] [--track requirement|technical|general]
```

### 2.2 Parameters

| Parameter | Type   | Required | Default  | Description                                      |
| --------- | ------ | -------- | -------- | ------------------------------------------------ |
| `source`  | string | Yes      | -        | Intent, interview result, goal, request, or file |
| `intent`  | string | No       | inferred | Related intent artifact                          |
| `id`      | string | No       | inferred | Stable objective ID, such as `o01-auth-baseline` |
| `track`   | string | No       | inferred | `requirement`, `technical`, or `general`         |

---

## 3. Preconditions

- The source request or source file is available.
- The Product Manager role file and interview template are loaded before interviewing.
- For normal feature or product work, a related Intent is available; direct entry is limited to
  bounded bug fixes or maintenance changes.
- If an intent is provided or clearly implied, read it before asking questions.
- If the source mentions or requires UI behavior, read relevant `docs/design/` references when available.
- If the source mentions or requires architecture, stack, storage, integration, or technical
  mechanisms for non-functional goals, read relevant `docs/engineering/` references when
  available.

---

## 4. Rules

- Ask only questions needed to make the objective concrete enough for specification generation.
- Keep the objective tied to one goal and one intent in the artifact chain.
- Treat the confirmed Objective as the upstream input for each specification Boundary; do not
  let a Boundary interview redefine the Objective.
- Require an Intent for normal feature or product work. Allow direct Objective entry only for a
  bounded bug fix or maintenance change, and record the direct-entry reason.
- Use the objective to define what must be delivered and verified, not how to implement it.
- Clarify scope, constraints, success criteria, open questions, and confirmation state.
- If the source is not narrow enough for one objective, do not create additional intent or objective artifacts; ask the user to choose the single artifact chain to clarify first.
- Do not create task, specification, code, test, or evidence artifacts.
- Do not mark an objective `confirmed` unless the source contains explicit confirmation or the user confirms it.

## Question Recommendation Rule

Before every question, provide a **Recommendation**, the **Rationale** (why it is
recommended), and an **Impact Assessment** (scope, traceability, and next-step impact). The recommendation
is guidance only and must not be treated as the user's confirmation.

---

## 5. Question Areas

Use only the areas that matter for the source.

### Outcome

- What concrete deliverable should this objective produce?
- Why is this the right deliverable to define now?
- Which goal and intent does this objective belong to?

### Scope

- What is in scope for this objective?
- What is explicitly out of scope?
- Is the boundary narrow enough to generate SRS, SDS, STS, CAS, CIS, and CSS without mixing unrelated concerns?

### Constraints

- Which product, workflow, UI, data, security, technical, or compatibility constraints shape the objective?
- Which `docs/design/` references are authoritative for UI behavior?
- Which `docs/engineering/` references are authoritative for technical constraints?

### Success Criteria

- What observable or testable criteria prove the objective is complete?
- Which criteria must be satisfied before task splitting can begin?
- Are there UI states, interactions, or accessibility checks that must be included?

### Open Questions

- Which questions block objective confirmation?
- Which questions can remain open but must be tracked?
- Who owns each unresolved question?

### Confirmation

- Is the objective ready to mark `confirmed`, or should it remain `draft`?
- Who confirmed it and when?

---

## 6. Steps

### Step 1: Load Context

1. Read the source.
2. Read the related intent when provided or clearly implied.
3. Read relevant design or technical references only when needed.
4. Check existing `docs/formulation/objectives/` to avoid duplicate or overlapping objective scope.

### Step 2: Draft Initial Understanding

Objective interviews emphasize deliverable boundary because the objective is the last formulation artifact before specification generation. This summary turns the selected intent into a concrete, verifiable objective without creating a task plan.
The confirmed Objective is then referenced by the SRS, SDS, STS, CAS, CIS, and CSS Boundaries.

Summarize:

- proposed objective title
- proposed objective ID or ID rule
- track
- artifact chain: one goal -> one intent -> one objective
- related goal and intent
- concrete deliverable outcome
- likely in-scope boundary
- likely out-of-scope boundary
- known constraints
- candidate success criteria
- open questions
- confirmation status

### Step 3: Ask Clarifying Questions

Ask concise questions only for gaps that affect objective identity, scope, constraints, success criteria, or confirmation.

If no blocking question remains, state that the objective is ready for generation.

### Step 4: Record Interview Result

1. Create or update one interview record using `.adc/templates/workflow/interview.md`.
2. Use `i{NN}-{slug}.md` under `docs/workflow/interviews/` for requirement or general work;
   use `o{NN}-{slug}.md` for a technical track.
3. Set the interview record `owner_role` to `product-manager` and preserve the related intent
   and source references in `refs.primary` or `refs.related`.
4. Set the interview record status to `clarified` only after the user confirms the result.
5. Complete the single interview record using `.adc/templates/workflow/interview.md`, including
   the target, upstream references, confirmed facts, unknowns, status, outcome, and next action.

### Step 5: Complete Interview Record

Return a compact interview result with:

- confirmed objective title
- proposed objective ID or ID rule
- track
- artifact chain: one goal -> one intent -> one objective
- related goal and intent
- objective goal statement
- background context
- in-scope and out-of-scope boundaries
- constraints
- success criteria
- open questions with owner and status
- confirmation status
- scope narrowing notes, if the source originally contained several candidate concerns

### Step 6: Handoff

Use `.adc/skills/generate/objective.md` to create the final objective artifact after the interview result is clear enough.

---

## 7. Output

| Output           | Purpose                                                                    |
| ---------------- | -------------------------------------------------------------------------- |
| Interview record | Durable clarification record and clarified source for objective generation |

Completion message should say whether the objective is ready to generate, which questions remain open, and whether the next stage is objective generation or more clarification.
