---
meta:
  type: goal
  id: "g{NN}-{slug}"
  title: "{Title}"
  track: "requirement | technical | general"
  status: "draft | confirmed | superseded"
  author: human user
  generate: AI Model
  owner_role: "project-manager"
  source: "{source-kind}"
  created: "YYYY-MM-DD"
  updated: "YYYY-MM-DD"
refs:
  intent: "docs/formulation/intents/{intent-id}.md"
  objective: "docs/formulation/objectives/{objective-id}.md"
  primary: "{source file path or prompt summary}"
  related:
    - "{optional related artifact path, document path, URL, or note}"
relations:
  supersedes: []
  superseded_by: null
---

# Goal: {Title}

---

## 1. Purpose

> Why does this goal exist? What milestone or decision does it establish?
> For a technical goal, name the architecture concern being settled, not a feature.

{One paragraph.}

---

## 2. Scope

### Covers

* {What this goal establishes}

### Does Not Cover

* {What is explicitly deferred to a later goal}

---

## 3. Confirmed Decisions

> The durable facts this goal establishes. For a technical goal, these become the source
> content for `docs/engineering/` files. For a requirement goal, these become the framing
> for the downstream objective.

* {Decision 1}
* {Decision 2}

---

## 4. Artifact Chain

> The workflow uses a single formulation chain before specification and execution:
> one goal -> one intent -> one objective -> specifications -> tasks -> implementation and verification.

> Specification requirements baseline is an exclusive choice: either the consolidated SRS
> route, or the complete role-split set of Functional Requirements, Non-Functional Requirements,
> and Business Analysis. The remaining SDS/CAS/CIS/CSS/STS artifacts consume the selected route.

| Stage         | Artifact                             | Path or Status                                  |
| ------------- | ------------------------------------ | ----------------------------------------------- |
| Formulation   | Goal                                 | `{this file}`                                   |
| Formulation   | Intent                               | `docs/formulation/intents/{intent-id}.md`          |
| Formulation   | Objective                            | `docs/formulation/objectives/{objective-id}.md` |
| Specification | Functional Requirements              | `docs/specs/sfr.md`                             |
| Specification | Functional Requirements Boundary     | `docs/workflow/boundaries/sfr-b{NN}-{slug}.md`  |
| Specification | Non-Functional Requirements          | `docs/specs/snfr.md`                            |
| Specification | Non-Functional Requirements Boundary | `docs/workflow/boundaries/snfr-b{NN}-{slug}.md` |
| Specification | Business Analysis                    | `docs/specs/sba.md`                             |
| Specification | Business Analysis Boundary           | `docs/workflow/boundaries/sba-b{NN}-{slug}.md`  |
| Specification | SRS                                  | `docs/specs/srs.md`                             |
| Specification | SRS Boundary                         | `docs/workflow/boundaries/srs-b{NN}-{slug}.md`  |
| Specification | SDS                                  | `docs/specs/sds.md`                             |
| Specification | SDS Boundary                         | `docs/workflow/boundaries/sds-b{NN}-{slug}.md`  |
| Specification | CAS                                  | `docs/specs/cas.md`                             |
| Specification | CAS Boundary                         | `docs/workflow/boundaries/cas-b{NN}-{slug}.md`  |
| Specification | CIS                                  | `docs/specs/cis.md`                             |
| Specification | CIS Boundary                         | `docs/workflow/boundaries/cis-b{NN}-{slug}.md`  |
| Specification | CSS                                  | `docs/specs/css.md`                             |
| Specification | CSS Boundary                         | `docs/workflow/boundaries/css-b{NN}-{slug}.md`  |
| Specification | STS                                  | `docs/specs/sts.md`                             |
| Specification | STS Boundary                         | `docs/workflow/boundaries/sts-b{NN}-{slug}.md`  |
| Execution     | Tasks                                | `docs/workflow/tasks/{task_id}.md`              |
| Execution     | Source Code                          | `{source path or status}`                       |
| Execution     | Test Code                            | `{test path or status}`                         |
| Verification  | Test Run                             | `{test report path or status}`                  |

---

## 5. Success Condition

> How do we know this goal is fulfilled?

* [ ] {Testable condition}

---

## 6. Notes

{Optional notes, source caveats, scope narrowing decisions, or cross-track references.}
