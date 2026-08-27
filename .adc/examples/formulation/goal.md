---
meta:
  type: goal
  id: "g01-software-issue-assistant-mvp"
  title: "Software Issue Assistant MVP"
  track: "requirement"
  status: "confirmed"
  author: human user
  generate: AI Model
  owner_role: "project-manager"
  source: "prompt"
  created: "2026-08-01"
  updated: "2026-08-01"
refs:
  intent: "docs/formulation/intents/i01-authentication-baseline.md"
  objective: "docs/formulation/objectives/o01-authentication-baseline.md"
  primary: "Prompt: Build an MVP assistant that lets authenticated users upload documents, search issue traces, receive cited answers, and create issues from answers."
  related:
    - "README.md"
    - "docs/design/Login.html"
relations:
  supersedes: []
  superseded_by: null
---

# Goal: Software Issue Assistant MVP

---

## 1. Purpose

Establish the MVP product milestone for an authenticated document and issue-trace assistant that can ingest project documents, answer user questions with evidence, and support issue creation from useful answers.

---

## 2. Scope

### Covers

- Authentication baseline for protected app usage.
- File upload and document list visibility.
- Document processing traceability.
- Issue trace search and cited answer assembly.
- Answer feedback and issue creation from answers.

### Does Not Cover

- Production deployment.
- Advanced RBAC and organization administration.
- SSO or external identity provider integration.
- Full project management workflow after issue creation.
- Multi-tenant billing, analytics, or operational dashboards.

---

## 3. Confirmed Decisions

- MVP is a React SPA with a FastAPI REST backend.
- Uploaded documents are indexed for retrieval and answer citation.
- Users must be authenticated before using protected core features.
- Answers must preserve evidence traceability.
- Issue creation starts from an answer and remains within MVP scope.

---

## 4. Artifact Chain

| Stage         | Artifact    | Path or Status                                               |
| ------------- | ----------- | ------------------------------------------------------------ |
| Formulation   | Goal        | `docs/formulation/goals/g01-software-issue-assistant-mvp.md` |
| Formulation   | Intent      | `docs/formulation/intents/i01-authentication-baseline.md`    |
| Formulation   | Objective   | `docs/formulation/objectives/o01-authentication-baseline.md` |
| Specification | SRS         | `docs/specs/srs.md`                                          |
| Specification | SDS         | `docs/specs/sds.md`                                          |
| Specification | CAS         | `docs/specs/cas.md`                                          |
| Specification | CIS         | `docs/specs/cis.md`                                          |
| Specification | CSS         | `docs/specs/css.md`                                          |
| Specification | STS         | `docs/specs/sts.md`                                          |
| Execution     | Tasks       | `docs/workflow/tasks/{task_id}.md`                           |
| Execution     | Source Code | `src/`                                                       |
| Execution     | Test Code   | `tests/`                                                     |
| Verification  | Test Run    | `docs/workflow/evidence/`                                    |

---

## 5. Success Condition

- [ ] Goal maps to exactly one intent and one objective.
- [ ] Specifications follow their dependency graph: SRS and CAS can start from shared context;
      SDS follows SRS; CIS follows SDS and CAS; CSS follows CAS and CIS; STS follows all five.
- [ ] Tasks can be generated from the completed specification set and executed through source code, test code, and test run stages.

---

## 6. Notes

This example goal is prompt-sourced. A file-sourced goal would place the source document path in `refs.primary` instead.
