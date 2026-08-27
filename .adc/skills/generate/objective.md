---
id: "generate-objective"
title: "Generate Objective"
category: "generate"
version: "1.0"
ai_role: "product-manager"
est_token_cost: 3000
depends_on:
  - ".adc/templates/formulation/objective.md"
  - ".adc/templates/workflow/interview.md"
  - ".adc/roles/product-manager.md"
  - "docs/formulation/intents/"
  - "docs/workflow/interviews/"
  - "docs/design/"
  - "docs/engineering/"
outputs:
  - path: "docs/formulation/objectives/o{NN}-{slug}.md"
    description: "Objective artifact"
---

# Generate Objective

## 1. Purpose

Generate the single objective artifact for one goal and intent chain.

An objective defines the deliverable boundary, constraints, success criteria, open questions, and confirmation state. It must be concrete enough for task splitting, but it must not become a task list, implementation design, or evidence log.
The generated artifact must belong to exactly one goal and one intent: one goal -> one intent -> one objective.

---

## 2. Inputs

### 2.1 Syntax

```bash
/adc-generate objective [--source <path-or-text>] [--id <objective-id>] [--title <title>] [--track requirement|technical|general] [--version <version>]
```

### 2.2 Parameters

| Parameter | Type   | Required | Default           | Description                                                  |
| --------- | ------ | -------- | ----------------- | ------------------------------------------------------------ |
| `source`  | string | Yes      | -                 | Intent, interview result, goal, source file, or user request |
| `id`      | string | No       | next objective ID | Stable objective ID, such as `o01-auth-baseline`             |
| `title`   | string | No       | inferred          | Human-readable objective title                               |
| `track`   | string | No       | inferred          | `requirement`, `technical`, or `general`                     |
| `version` | string | No       | `V1`              | Objective version                                            |

---

## 3. Preconditions

- `.adc/templates/formulation/objective.md` exists.
- `docs/formulation/objectives/` exists or can be created.
- The source is clear enough to define scope and success criteria.
- The Product Manager role file is loaded before generation.
- If the source references an intent or interview, read those files before generating the objective.
- If UI behavior is in scope, read relevant `docs/design/` references when available.
- If technical constraints are in scope, read relevant `docs/engineering/` references when available.

---

## 4. Rules

- Produce exactly one objective per run and keep it tied to one goal and one intent.
- Set `meta.owner_role` to `product-manager` for every generated objective.
- Set `meta.author` to `human user` and `meta.generate` to `AI Model` for every generated objective.
- Require an Intent for normal feature or product work. Allow direct Objective entry only for a
  bounded bug fix or maintenance change, and record the direct-entry reason.
- Keep the objective small enough to split into focused tasks.
- Use the objective to define what must be delivered and verified, not how to implement it.
- Put deliverable boundaries in `Scope`.
- Put measurable completion checks in `Success Criteria`.
- Put unresolved blocking or non-blocking questions in `Open Questions`.
- Use front matter `refs.primary` for the main source and `refs.related` for any supporting sources.
- Use `o{NN}-{slug}` for requirement-track objectives.
- Use `o{NN}-{slug}` for technical-track objectives.
- Use only these `meta.status` values: `draft`, `confirmed`, `in_progress`, `completed`, or
  `superseded`. Use `draft` before human confirmation, `confirmed` after scope approval,
  `in_progress` during implementation, `completed` after acceptance, and `superseded` when
  replaced by a newer objective.
- Preserve `refs.goal`, `refs.intent`, and `refs.interview` whenever the related paths are known.
- Do not create task, code, spec, or evidence files in this skill.
- Do not mark an objective `confirmed` unless the source contains explicit confirmation or the user asks for a confirmed objective.

---

## 5. Steps

### Step 1: Load Template And Source

1. Read `.adc/templates/formulation/objective.md`.
2. Read the source path or capture the provided source text.
3. Read related intent, interview, goal, design, or technical references when they are explicitly named or clearly needed.

### Step 2: Determine Identity

1. Choose the next stable objective ID if none is provided.
2. Create a lowercase slug from the title.
3. Resolve the output path:

```text
docs/formulation/objectives/{objective-id}.md
```

### Step 3: Confirm Objective Boundary

1. Identify the single deliverable outcome.
2. Separate in-scope work from out-of-scope work.
3. Confirm the objective can later be split into multiple executable tasks without mixing unrelated concerns.
4. If the source contains several objective-sized concerns, do not create additional intent or objective artifacts; narrow to the selected artifact chain or ask the user to choose one.

### Step 4: Fill Objective Content

1. Fill front matter `meta`, `refs`, and `relations`, with `meta.owner_role` set to
   `product-manager`, `meta.author` set to `human user`, and `meta.generate` set to `AI Model`.
2. Preserve the upstream goal, intent, and interview record in `refs.goal`, `refs.intent`, and
   `refs.interview` when those references exist.
3. Write `Goal` as the concrete delivery outcome and reason for doing it now.
4. Write `Background` from source context and prior artifacts.
5. Write `Scope` with explicit in-scope and out-of-scope lists.
6. Write `Constraints` as a concise table.
7. Write `Success Criteria` as testable checks.
8. Write `Open Questions` with owner and status.
9. Fill `Confirmation` only when confirmed; otherwise mark the objective as draft.

### Step 5: Validate

1. Ensure the file follows `.adc/templates/formulation/objective.md`.
2. Ensure the objective is not a task plan.
3. Ensure success criteria are observable or testable.
4. Ensure open questions do not contradict confirmed scope.
5. Ensure paths use the current `.adc/`, `docs/formulation/objectives/`, `docs/formulation/intents/`,
   and `docs/workflow/interviews/` layout.
6. Ensure `refs.goal`, `refs.intent`, and `refs.interview` are preserved when those inputs exist.
7. Ensure no unresolved template placeholder remains in `meta.owner_role`, `meta.author`, or
   `meta.generate`.

---

## 6. Output

| Artifact  | Path                                            |
| --------- | ----------------------------------------------- |
| Objective | `docs/formulation/objectives/{objective-id}.md` |

Completion message should include the created or updated objective path, whether it is draft or confirmed, any blocking questions before task splitting, and the next specification stage: SRS.
