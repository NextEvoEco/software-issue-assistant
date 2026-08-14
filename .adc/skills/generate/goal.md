---
id: "generate-goal"
title: "Generate Goal"
category: "generate"
version: "1.0"
ai_role: "project-manager"
est_token_cost: 2500
depends_on:
  - ".adc/templates/formulation/goal.md"
  - ".adc/templates/workflow/interview.md"
  - ".adc/roles/project-manager.md"
  - "docs/workflow/interviews/"
  - "docs/design/"
  - "docs/engineering/"
outputs:
  - path: "docs/formulation/goals/g{NN}-{slug}.md"
    description: "Goal artifact"
---

# Generate Goal

## 1. Purpose

Generate one goal artifact from a prompt, file, imported request, or clarified goal interview record.

A goal records a durable milestone, product direction, or technical decision boundary. One goal maps to one intent and one objective before specification and execution begin.
The generated artifact must preserve exactly one formulation chain: one goal -> one intent -> one objective.

---

## 2. Inputs

### 2.1 Syntax

```bash
/adc-generate goal [--source <path-or-text>] [--id <goal-id>] [--title <title>] [--track requirement|technical|general]
```

### 2.2 Parameters

| Parameter | Type   | Required | Default      | Description                                                          |
| --------- | ------ | -------- | ------------ | -------------------------------------------------------------------- |
| `source`  | string | Yes      | -            | Prompt text, source file path, imported request, or interview result |
| `id`      | string | No       | next goal ID | Stable goal ID, such as `g01-product-mvp`                            |
| `title`   | string | No       | inferred     | Human-readable goal title                                            |
| `track`   | string | No       | inferred     | `requirement`, `technical`, or `general`                             |

---

## 3. Preconditions

- `.adc/templates/formulation/goal.md` exists.
- `docs/formulation/goals/` exists or can be created.
- The Project Manager role file is loaded before generation.
- The source prompt, source file, or interview result is available.
- If the source is a file path, read the file before generating the goal.
- If UI direction is included, read relevant `docs/design/` references when available.
- If technical direction is included, read relevant `docs/engineering/` references when available.

---

## 4. Rules

- Produce exactly one goal per run.
- Preserve whether the goal came from a prompt, file, imported request, or interview result in `meta.source`.
- Use `refs.primary` for the source file path or prompt summary.
- Use `refs.related` only for supporting artifacts, documents, URLs, or notes that matter.
- Set `meta.owner_role` to `project-manager` for every generated goal.
- Set `meta.author` to `human user` and `meta.generate` to `AI Model` for every generated goal.
- Keep the goal aligned to one artifact chain: one goal, one intent, one objective.
- If the source describes several unrelated goals or intents, do not create additional intent artifacts; narrow the source to one selected chain or ask the user to choose the single chain to record.
- Put durable decisions in `Confirmed Decisions`.
- Put the expected single intent and single objective, with known paths or status, in `Artifact Chain`.
- Use `g{NN}-{slug}` for requirement-track goals unless the project has a different local numbering rule.
- Use `o{NN}-{slug}` for technical-track goals.
- Do not create intent, interview, objective, task, code, spec, or evidence files in this skill.
- Do not mark a goal `confirmed` unless the source contains explicit confirmation or the user asks for a confirmed goal.

---

## 5. Steps

### Step 1: Load Template And Source

1. Read `.adc/templates/formulation/goal.md`.
2. Read the source file or capture the source prompt text.
3. Read related design or technical references only when explicitly named or clearly needed.
4. Check existing `docs/formulation/goals/` to avoid duplicate or overlapping goal scope.

### Step 2: Determine Identity

1. Choose the next stable goal ID if none is provided.
2. Create a lowercase slug from the title.
3. Resolve the output path:

```text
docs/formulation/goals/{goal-id}.md
```

### Step 3: Confirm Goal Boundary

1. Identify the milestone, product direction, or technical decision being established.
2. Separate covered scope from explicitly deferred scope.
3. Confirm the goal can map to one intent and one objective.
4. If the source contains multiple unrelated goals or intents, generate only the selected chain and note the scope narrowing decision.

### Step 4: Fill Goal Content

1. Fill front matter `meta`, `refs`, and `relations`, with `meta.owner_role` set to
   `project-manager`, `meta.author` set to `human user`, and `meta.generate` set to `AI Model`.
2. Preserve the source interview record in `refs.related` when generation used an interview.
3. Write `Purpose` as the durable reason this goal exists.
4. Write `Scope` with covered and excluded areas.
5. Write `Confirmed Decisions` as durable facts from the source.
6. Write `Artifact Chain` with exactly one intent and one objective, using known paths or
   `"not yet created"`.
7. Write `Success Condition` as testable conditions for goal fulfillment.
8. Write `Notes` only for source caveats, scope narrowing decisions, or cross-track references.

### Step 5: Validate

1. Ensure the file follows `.adc/templates/formulation/goal.md`.
2. Ensure the goal is not an intent, objective, or task plan.
3. Ensure the source type and primary reference are preserved.
4. Ensure confirmed decisions are supported by the source.
5. Ensure paths use the current `.adc/`, `docs/formulation/goals/`, and `docs/workflow/` layout.

---

## 6. Output

| Artifact | Path                                  |
| -------- | ------------------------------------- |
| Goal     | `docs/formulation/goals/{goal-id}.md` |

Completion message should include the created or updated goal path, whether it is draft or confirmed, and the next single intent path or status.
