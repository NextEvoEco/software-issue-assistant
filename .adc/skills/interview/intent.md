---
id: "interview-intent"
title: "Interview Intent"
category: "interview"
version: "1.0"
ai_role: "requirements-facilitator"
est_token_cost: 2000
depends_on:
  - ".adc/templates/formulation/intent.md"
  - ".adc/templates/workflow/interview.md"
  - ".adc/roles/requirements-facilitator.md"
  - "docs/formulation/goals/"
  - "docs/design/"
  - "docs/engineering/"
outputs:
  - path: "docs/workflow/interviews/i{NN}-{slug}.md"
    description: "Intent clarification interview record"
---

# Interview Intent

## 1. Purpose

Clarify a raw user request, goal, or imported source until it is ready to become the single intent for one artifact chain.

This skill asks only the questions needed to define intent scope. It does not write objectives, tasks, implementation plans, or evidence.
The intent must belong to exactly one goal and map to exactly one objective: one goal -> one intent -> one objective.

---

## 2. Inputs

### 2.1 Syntax

```bash
/adc-interview intent [--source <path-or-text>] [--goal <goal-path>] [--track requirement|technical]
```

### 2.2 Parameters

| Parameter | Type   | Required | Default     | Description                                |
| --------- | ------ | -------- | ----------- | ------------------------------------------ |
| `source`  | string | Yes      | -           | User request, goal excerpt, or source file |
| `goal`    | string | No       | inferred    | Related goal artifact                      |
| `track`   | string | No       | requirement | `requirement` or `technical`               |

---

## 3. Preconditions

- The source request or source file is available.
- The Requirements Facilitator role file and interview template are loaded before interviewing.
- If a goal is provided, read it before asking questions.
- If the source mentions or requires UI behavior, read relevant `docs/design/` references when available.
- If the source mentions or requires architecture, stack, storage, integration, or technical
  mechanisms for non-functional goals, read relevant `docs/engineering/` references when
  available.

---

## 4. Rules

- Ask the smallest useful set of questions.
- Keep the interview focused on intent boundary, not objective details.
- Keep the intent linked to exactly one goal and record the expected single objective.
- Identify whether the request is narrow enough for one intent and one objective.
- If the source is not narrow enough for one artifact chain, do not create additional intent artifacts; ask the user to choose the single chain to clarify first.
- Separate confirmed facts from assumptions and open questions.
- Treat technical architecture concerns as technical-track candidates; do not resolve them
  inside a requirement-track intent interview. Product-level non-functional goals belong to
  the requirement track and may be clarified through [snfr.md](snfr.md).
- Do not create or modify source code.
- Do not create objective, task, or evidence artifacts.

## Question Recommendation Rule

Before every question, provide a **Recommendation**, the **Rationale** (why it is
recommended), and an **Impact Assessment** (scope, traceability, and next-step impact). The recommendation
is guidance only and must not be treated as the user's confirmation.

---

## 5. Question Areas

Use only the areas that matter for the source.

### Outcome

- What user-facing or technical outcome should exist?
- What problem should this solve?
- Who benefits from this outcome?

### Scope

- What is included?
- What is explicitly excluded?
- Is this small enough to map to exactly one objective?

### Constraints

- Are there business, workflow, data, UI, technical, security, or compatibility constraints?
- Are any design files authoritative?
- Are any technical decisions already confirmed or still pending?

### Unknowns

- What must be clarified before objective generation?
- Which decisions can be deferred to interview/objective work?

### Traceability

- Which goal, source request, design reference, or technical reference should this intent cite?
- Does this intent supersede or depend on another intent?

---

## 6. Steps

### Step 1: Load Context

1. Read the source.
2. Read the related goal when provided or clearly implied.
3. Read relevant design or technical references only when needed.
4. Check existing `docs/formulation/intents/` to avoid duplicate or overlapping intent scope.

### Step 2: Draft Initial Understanding

Intent interviews emphasize request interpretation because the intent artifact preserves the user's requested outcome. Unlike goal interviews, this summary records the original request meaning first, then captures traceability in the interview result.

Summarize:

- proposed intent title
- artifact chain: one goal -> one intent -> one objective
- related goal and expected objective
- proposed track
- intended outcome
- likely in-scope boundary
- likely out-of-scope boundary
- known constraints
- unknowns

### Step 3: Ask Clarifying Questions

Ask concise questions only for gaps that affect intent identity, scope, or traceability.

If no blocking question remains, state that the intent is ready for generation.

### Step 4: Record Interview Result

1. Create or update one interview record using `.adc/templates/workflow/interview.md`.
2. Use `i{NN}-{slug}.md` under `docs/workflow/interviews/` for requirement or general work;
   use `o{NN}-{slug}.md` for a technical track.
3. Set the interview record `owner_role` to `requirements-facilitator` and preserve the
   related goal or source reference in `refs.primary` or `refs.related`.
4. Set the interview record status to `clarified` only after the user confirms the result.
5. Complete the single interview record using `.adc/templates/workflow/interview.md`, including
   the target, upstream references, confirmed facts, unknowns, status, outcome, and next action.

### Step 5: Complete Interview Record

Return a compact interview result with:

- confirmed intent title
- proposed intent ID or ID rule
- track
- artifact chain: one goal -> one intent -> one objective
- related goal and expected objective
- original request summary
- motivation
- known constraints
- unknowns
- references
- scope narrowing notes, if the source originally contained several candidate concerns

### Step 6: Handoff

Use `.adc/skills/generate/intent.md` to create the final intent artifact after the interview result is clear enough.

---

## 7. Output

| Output           | Purpose                                                                 |
| ---------------- | ----------------------------------------------------------------------- |
| Interview record | Durable clarification record and clarified source for intent generation |

Completion message should say whether the intent is ready to generate or which questions remain open.
