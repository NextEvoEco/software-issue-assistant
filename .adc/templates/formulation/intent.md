---
meta:
  type: intent
  id: "i{NN}-{slug}"
  title: "{Title}"
  track: "requirement | technical | general"
  status: "draft | confirmed | superseded"
  author: human user
  generate: AI Model
  owner_role: "product-manager"
  source: "{source-kind}"
  created: "YYYY-MM-DD"
  updated: "YYYY-MM-DD"
refs:
  goal: "docs/formulation/goals/g{NN}-{slug}.md"
  interview: "docs/workflow/interviews/i{NN}-{slug}.md"
  objective: "docs/formulation/objectives/o{NN}-{slug}.md"
  design:
    - "docs/design/{reference}.md"
  tech:
    - "docs/engineering/{reference}.md"
relations:
  supersedes: []
  superseded_by: null
---

# Intent: {Title}

---

## 1. Original Request

> What did the user ask for?

{Record the original request in concise form. Preserve the user's framing without turning it into a solution plan.}

---

## 2. Motivation

> Why does this request matter?

{Describe the user goal, pain point, or desired outcome.}

---

## 3. Known Constraints

> List any constraints already known before interview or planning.

- {Constraint 1}
- {Constraint 2}
- {For UI requests: applicable `docs/design/` files and whether they are authoritative or being changed}
- {For technical concerns: note the concern and link the related `docs/engineering/` reference if one exists}

---

## 4. Unknowns

> What still needs clarification before objective definition?

- {Unknown 1}
- {Unknown 2}

---

## 5. Notes

{Optional notes that help preserve original intent without turning this file into an objective, task list, or evidence log.}
