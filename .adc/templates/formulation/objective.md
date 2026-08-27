---
meta:
  type: objective
  id: "o{NN}-{slug}"
  title: "{Title}"
  track: "requirement | technical | general"
  status: "draft | confirmed | in_progress | completed | superseded"
  author: human user
  generate: AI Model
  owner_role: "product-manager"
  source: "{source-kind}"
  created: "YYYY-MM-DD"
  updated: "YYYY-MM-DD"
refs:
  goal: "docs/formulation/goals/g{NN}-{slug}.md"
  intent: "docs/formulation/intents/i{NN}-{slug}.md"
  interview: "docs/workflow/interviews/i{NN}-{slug}.md"
  primary: "{primary source path or text summary}"
  related:
    - "{optional related artifact path, document path, URL, or note}"
relations:
  supersedes: []
  superseded_by: null
---

# Objective: {Title}

---

## 1. Goal

> What problem does this version solve?
> Why is this the right thing to build now?

{Describe the user's goal and the motivation behind this objective.}

---

## 2. Background

> Context that explains why this objective exists.

{Optional: link to prior version, intent, interview result, user pain point, business driver, or technical decision.}

---

## 3. Scope

### In Scope

* {Feature or behavior that must be delivered}
* {Feature or behavior that must be delivered}

### Out of Scope

* {Feature explicitly excluded from this version}
* {Feature that belongs to a later version}

---

## 4. Constraints

> Constraints that shape delivery or verification.

| Type   | Constraint     |
| ------ | -------------- |
| {Type} | {Constraint 1} |
| {Type} | {Constraint 2} |

---

## 5. Success Criteria

> How will we know this objective is complete?

* [ ] {Testable criterion 1}
* [ ] {Testable criterion 2}
* [ ] {Testable criterion 3}
* [ ] {For UI objectives: appearance, states, and interactions match the referenced design}

---

## 6. Open Questions

> Unresolved issues at the time of writing. Resolve blocking questions before task splitting begins.

| #   | Question   | Owner      | Status          |
| --- | ---------- | ---------- | --------------- |
| 1   | {Question} | Human / AI | open / resolved |

---

## 7. Confirmation

**Confirmed by:** {Human name or "user"}
**Confirmed at:** YYYY-MM-DD HH:MM

> Signature: {free-form confirmation note from the human, e.g., "LGTM, proceed"}
