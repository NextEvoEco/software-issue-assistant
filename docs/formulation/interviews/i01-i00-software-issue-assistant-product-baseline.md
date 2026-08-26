---
meta:
  type: interview
  id: "i01-i00-software-issue-assistant-product-baseline"
  title: "Intent Unknowns Confirmation: Software Issue Assistant Product Baseline"
  category: "interview-intent"
  target: "intent"
  requirements_baseline: "not_applicable"
  track: "requirement"
  status: "clarified"
  source: "conversation"
  author: human user
  generate: AI Model
  created: "2026-08-26"
  updated: "2026-08-26"
  owner_role: "requirements-facilitator"
refs:
  target: "docs/formulation/intents/i00-software-issue-assistant-product-baseline.md"
  boundary: null
  primary: "docs/formulation/intents/i00-software-issue-assistant-product-baseline.md"
  related:
    - "docs/formulation/goals/g00-product-goals-roadmap.md"
    - "docs/formulation/interviews/i00-g00-product-goals-roadmap.md"
relations:
  supersedes: []
  superseded_by: null
---

# Interview: Intent Unknowns Confirmation: Software Issue Assistant Product Baseline

---

## 1. Goal Of This Interview

Confirm the remaining unknowns in `docs/formulation/intents/i00-software-issue-assistant-product-baseline.md` so the intent can be treated as ready for objective generation.

---

## 2. Context

The current intent captures the Software Issue Assistant product baseline from the clarified g00 roadmap and prior goal interview. It still had three unresolved decisions:

- file delete recovery and retention policy
- rating conversion between user stars, AI self-review, and 10-point history analytics
- whether the next objective should cover the complete product baseline or a smaller MVP version

---

## 3. Questions And Answers

### Q1: File Delete Policy

**Question:** Should file deletion use soft delete with a 30-day recovery window and clear indexed/file content after 90 days?

**Reason:** This affects File List detail, delete confirmation, storage rules, audit behavior, SDS, and STS.

**Answer:** Yes.

**Answered by:** user

**Status:** answered

---

### Q2: Rating Conversion Rule

**Question:** Should user feedback use 5-star half-star input, convert internally to a 10-point scale, and use 0-10 scores for each AI self-review dimension and historical averages?

**Reason:** This keeps the UI simple while preserving consistent scoring precision for feedback history and analytics.

**Answer:** Yes.

**Answered by:** user

**Status:** answered

---

### Q3: Next Objective Scope

**Question:** Should the next objective be a smaller MVP objective, or should it cover the complete product version and split phases later at task decomposition?

**Reason:** This determines whether objective generation narrows scope early or preserves the complete product baseline until task split.

**Answer:** Use the complete version for the objective. Split phases later during task decomposition.

**Answered by:** user

**Status:** answered

---

## 4. Confirmed Facts

- File deletion uses soft delete.
- Deleted files have a 30-day recovery window.
- Indexed content and stored file content are cleared after 90 days.
- User rating input uses 5 stars with half-star support.
- User rating is converted internally to a 10-point scale.
- AI self-review dimensions use 0-10 scores.
- Feedback History and analytics use direct 10-point averages.
- The next requirement objective should cover the complete product version.
- Implementation phases should be split later during task decomposition, not during intent or objective formulation.

---

## 5. Remaining Unknowns

None.

---

## 6. Outcome

**Result:** ready_for_objective

The intent is clarified and can be used to generate the complete-version objective for Software Issue Assistant.

---

## 7. Notes

The user explicitly chose a complete objective scope while deferring phased delivery to task splitting.
