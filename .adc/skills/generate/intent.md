---
id: "generate-intent"
title: "Generate Intent"
category: "generate"
version: "1.0"
ai_role: "product-manager"
est_token_cost: 2500
depends_on:
  - ".adc/templates/formulation/intent.md"
  - ".adc/templates/workflow/interview.md"
  - ".adc/roles/product-manager.md"
  - "docs/formulation/goals/"
  - "docs/workflow/interviews/"
  - "docs/design/"
  - "docs/engineering/"
outputs:
  - path: "docs/formulation/intents/i{NN}-{slug}.md"
    description: "Intent artifact"
---

# Generate Intent

## 1. Purpose

Generate the single intent artifact for one goal chain.

An intent captures the user's requested outcome, motivation, known constraints, and unknowns. It must not become an objective, task plan, implementation design, or evidence log.
The generated artifact must belong to exactly one goal and map to exactly one objective: one goal -> one intent -> one objective.

---

## 2. Inputs

### 2.1 Syntax

```bash
/adc-generate intent [--source <path-or-text>] [--id <intent-id>] [--title <title>] [--track requirement|technical]
```

### 2.2 Parameters

| Parameter | Type   | Required | Default        | Description                                          |
| --------- | ------ | -------- | -------------- | ---------------------------------------------------- |
| `source`  | string | Yes      | -              | Goal, interview record, user request, or source file |
| `id`      | string | No       | next intent ID | Stable intent ID, such as `i01-auth-baseline`        |
| `title`   | string | No       | inferred       | Human-readable intent title                          |
| `track`   | string | No       | requirement    | `requirement` or `technical`                         |

---

## 3. Preconditions

- `.adc/templates/formulation/intent.md` exists.
- `docs/formulation/intents/` exists or can be created.
- The Product Manager role file is loaded before generation.
- If the source is a goal, read that goal before generating the intent.
- If the source is an interview record, read the related upstream goal or request as well.
- If UI behavior is involved, read relevant files under `docs/design/`.
- If technical constraints are involved, read relevant files under `docs/engineering/`.

---

## 4. Rules

- Produce exactly one intent per run.
- Set `meta.owner_role` to `product-manager` for every generated intent.
- Set `meta.author` to `human user` and `meta.generate` to `AI Model` for every generated intent.
- Keep the scope suitable for exactly one objective.
- Preserve the user's original framing in `Original Request`.
- Put confirmed facts in `Known Constraints`.
- Put unresolved decisions in `Unknowns`.
- Cross-reference related goal, interview, objective, design, and technical files in front matter when known.
- Use `i{NN}-{slug}` for requirement-track intents.
- Use `o{NN}-{slug}` for technical-track intents only when the intent is primarily about architecture, stack, structure, or implementation constraints.
- Preserve `refs.goal`, `refs.interview`, and `refs.objective` whenever the related paths are known.
- Do not decide implementation details inside a requirement-track intent; note them as technical concerns instead.
- Do not create interview, objective, task, or evidence files in this skill.

---

## 5. Steps

### Step 1: Load Template And Source

1. Read `.adc/templates/formulation/intent.md`.
2. Read the source path or capture the provided source text.
3. Read related goal, design, or tech references when they are explicitly named or clearly needed.

### Step 2: Determine Identity

1. Choose the next stable intent ID if none is provided.
2. Create a lowercase slug from the title.
3. Resolve the output path:

```text
docs/formulation/intents/{intent-id}.md
```

### Step 3: Classify Scope

1. Identify the single user-facing or technical outcome.
2. Confirm the intent maps to one objective.
3. If the source contains several intent-sized or objective-sized concerns, do not create additional intent artifacts; narrow to the selected artifact chain or ask the user to choose one.

### Step 4: Fill Intent Content

1. Fill front matter `meta`, `refs`, and `relations`, with `meta.owner_role` set to
   `product-manager`, `meta.author` set to `human user`, and `meta.generate` set to `AI Model`.
2. Write `Original Request` from the source.
3. Write `Motivation` as the reason this intent matters.
4. Write `Known Constraints` as confirmed boundaries.
5. Write `Unknowns` as interview questions that remain unresolved.
6. Preserve the upstream goal in `refs.goal`, the interview record in `refs.interview`, and
   the expected objective path or status in `refs.objective` when known.
7. Write `Notes` only for traceability or scope narrowing decisions.

### Step 5: Validate

1. Ensure the file follows `.adc/templates/formulation/intent.md`.
2. Ensure the intent is not an objective or task plan.
3. Ensure paths use the current `.adc/`, `docs/formulation/goals/`, `docs/formulation/intents/`,
   and `docs/workflow/interviews/` layout.
4. Ensure `refs.interview` is preserved when an interview record was used.
5. Ensure no unresolved template placeholder remains in `meta.owner_role`, `meta.author`, or
   `meta.generate`.
6. Ensure the output path is stable and machine-readable.

---

## 6. Output

| Artifact | Path                                   |
| -------- | -------------------------------------- |
| Intent   | `docs/formulation/intents/{intent-id}.md` |

Completion message should include the created or updated intent path and any unresolved unknowns that require interview.
