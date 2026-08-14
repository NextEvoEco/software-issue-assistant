---
id: "interview-goal"
title: "Interview Goal"
category: "interview"
version: "1.0"
ai_role: "requirements-facilitator"
est_token_cost: 2000
depends_on:
  - ".adc/templates/formulation/goal.md"
  - ".adc/templates/workflow/interview.md"
  - ".adc/roles/requirements-facilitator.md"
  - "docs/formulation/goals/"
  - "docs/design/"
  - "docs/engineering/"
outputs:
  - path: "docs/workflow/interviews/i{NN}-{slug}.md"
    description: "Goal clarification interview record"
---

# Interview Goal

## 1. Purpose

Clarify a prompt-sourced or file-sourced goal until it is ready to be recorded as a goal artifact.

A goal establishes a durable milestone, product direction, or technical decision boundary. It should be clear enough to map to exactly one intent and one objective.
The interview must make that one-to-one chain explicit: one goal -> one intent -> one objective.

---

## 2. Inputs

### 2.1 Syntax

```bash
/adc-interview goal [--source <path-or-text>] [--id <goal-id>] [--track requirement|technical|general]
```

### 2.2 Parameters

| Parameter | Type   | Required | Default  | Description                                                 |
| --------- | ------ | -------- | -------- | ----------------------------------------------------------- |
| `source`  | string | Yes      | -        | Prompt text, source file path, imported request, or summary |
| `id`      | string | No       | inferred | Stable goal ID, such as `g01-product-mvp`                   |
| `track`   | string | No       | inferred | `requirement`, `technical`, or `general`                    |

---

## 3. Preconditions

- The source prompt or source file is available.
- The Requirements Facilitator role file and interview template are loaded before interviewing.
- If the source is a file path, read it before asking questions.
- If the source mentions or requires UI direction, read relevant `docs/design/` references when available.
- If the source mentions or requires technical direction, read relevant `docs/engineering/` references when available.

---

## 4. Rules

- Ask only questions needed to define the goal's purpose, scope, decisions, and success condition.
- Preserve whether the goal came from a file or prompt in `meta.source` and `refs.primary`.
- Keep the goal aligned to one artifact chain: one goal, one intent, one objective.
- Separate confirmed decisions from open questions.
- If the source contains multiple unrelated goals or intents, do not create additional intent artifacts; ask which single artifact chain should be recorded first.
- Do not create intent, objective, task, code, spec, or evidence artifacts in this skill.
- Do not mark a goal `confirmed` unless the source contains explicit confirmation or the user confirms it.

## Question Recommendation Rule

Before every question, provide a **Recommendation**, the **Rationale** (why it is
recommended), and an **Impact Assessment** (scope, traceability, and next-step impact). The recommendation
is guidance only and must not be treated as the user's confirmation.

---

## 5. Question Areas

Use only the areas that matter for the source.

### Source

- Is the goal sourced from a prompt, a file, or an imported request?
- Which source should be treated as primary?
- Are there supporting source documents that affect the goal boundary?

### Purpose

- What milestone or decision should this goal establish?
- Why does this goal matter now?

### Scope

- What should this goal cover?
- What should this goal explicitly not cover?
- Is the goal narrow enough to map to one intent and one objective?

### Decisions

- Which facts are already confirmed?
- Which technical or product decisions should not be invented yet?

### Success

- How will we know this goal has been fulfilled?
- What downstream artifacts should exist after the goal is used?

---

## 6. Steps

### Step 1: Load Source

1. Read the source file or capture the source prompt.
2. Read related design or technical references only when needed.
3. Check existing `docs/formulation/goals/` to avoid duplicate or overlapping goal scope.

### Step 2: Draft Initial Understanding

Goal interviews emphasize source identity because the goal artifact preserves where the artifact chain begins. Unlike intent interviews, this summary records source type and primary reference before interpreting the request.

Summarize:

- proposed goal title
- proposed track
- source type and primary reference
- expected intent and objective relationship
- purpose
- likely covered scope
- likely excluded scope
- confirmed decisions
- success condition

### Step 3: Ask Clarifying Questions

Ask concise questions only for gaps that affect goal identity, scope, confirmation, or traceability.

If no blocking question remains, state that the goal is ready to record.

### Step 4: Record Interview Result

1. Create or update one interview record using `.adc/templates/workflow/interview.md`.
2. Use `i{NN}-{slug}.md` under `docs/workflow/interviews/` for requirement or general work;
   use `o{NN}-{slug}.md` for a technical track.
3. Set the interview record `owner_role` to `requirements-facilitator` and preserve the
   selected goal reference in `refs.primary` or `refs.related`.
4. Set the interview record status to `clarified` only after the user confirms the result.
5. Complete the single interview record using `.adc/templates/workflow/interview.md`, including
   the target, upstream references, confirmed facts, unknowns, status, outcome, and next action.

### Step 5: Complete Interview Record

Return a compact interview result with:

- confirmed goal title
- proposed goal ID or ID rule
- track
- artifact chain: one goal -> one intent -> one objective
- source type
- primary reference
- purpose
- scope
- confirmed decisions
- downstream artifact expectations
- success condition
- unresolved questions

---

## 7. Output

| Output           | Purpose                                                               |
| ---------------- | --------------------------------------------------------------------- |
| Interview record | Durable clarification record and clarified source for goal generation |

Completion message should say whether the goal is ready to record or which questions remain open.
