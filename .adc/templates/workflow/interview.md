---
meta:
  type: interview
  id: "{interview-id}"
  title: "{Title}"
  category: "{interview-skill-name}"
  target: "goal | intent | objective | boundary | srs | sds | sts | cas | cis | css | snfr | sba | sfr | engineering"
  requirements_baseline: "srs | role-split | not_applicable"
  track: "requirement | technical | general"
  status: "open | clarified | confirmed | superseded"
  source: "{source-kind}"
  author: human user
  generate: AI Model
  created: "YYYY-MM-DD"
  updated: "YYYY-MM-DD"
  owner_role: "{role-name}"
refs:
  target: "{target artifact or Boundary path}"
  boundary: "{optional Boundary path}"
  primary: "{primary source path or text summary}"
  related:
    - "{optional related artifact path, document path, URL, or note}"
relations:
  supersedes: []
  superseded_by: null
---

# Interview: {Title}

---

## 1. Goal Of This Interview

> What uncertainty is this interview trying to remove?

{Describe the purpose of the interview. Keep it focused on the decision or artifact this interview supports.}

---

## 2. Context

> What does the interviewer need to know before asking questions?

{Summarize relevant source material, prior decisions, assumptions, and references.}

---

## 3. Questions And Answers

### Q1: {Short question title}

**Question:** {Question}

**Reason:** {Why this matters}

**Answer:** {Answer or "pending"}

**Answered by:** user | AI | source document | other

**Status:** open | answered | deferred | not_applicable

---

## 4. Confirmed Facts

- {Fact, requirement, constraint, decision, or preference confirmed during interview}
- {Fact, requirement, constraint, decision, or preference confirmed during interview}

---

## 5. Remaining Unknowns

- {Unknown still unresolved}
- {Unknown still unresolved}

---

## 6. Outcome

> What can happen next?

**Result:** ready_for_intent | ready_for_objective | ready_for_boundary | ready_for_spec | needs_more_interview | blocked | deferred

{Summarize the outcome and name the next recommended artifact or action.}

---

## 7. Notes

{Optional notes, split rationale, source caveats, or decisions intentionally deferred.}
