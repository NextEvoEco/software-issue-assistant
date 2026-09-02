---
meta:
  type: task-plan
  id: "o00-task-plan"
  title: "Software Issue Assistant Product Baseline — Implementation Task Plan"
  track: "requirement"
  status: "confirmed"
  phase: "implementation"
  author: human user
  generate: AI Model
  owner_role: "delivery-planner"
  created: "2026-09-02"
  updated: "2026-09-02"
refs:
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  requirements_baseline: "srs"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/sts.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  boundaries:
    - "docs/workflow/boundaries/srs-b00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/boundaries/srs-b01-llm-connection-model-configuration.md"
    - "docs/workflow/boundaries/sds-b00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/boundaries/sds-b01-llm-connection-model-configuration.md"
    - "docs/workflow/boundaries/cas-b00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/boundaries/cas-b01-llm-connection-model-configuration.md"
    - "docs/workflow/boundaries/cis-b00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/boundaries/cis-b01-llm-connection-model-configuration.md"
    - "docs/workflow/boundaries/css-b00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/boundaries/css-b01-llm-connection-model-configuration.md"
    - "docs/workflow/boundaries/sts-b00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/boundaries/sts-b01-llm-connection-model-configuration.md"
  design: "docs/design/"
relations:
  supersedes: []
  superseded_by: null
---

# Objective Task Plan: Software Issue Assistant Product Baseline (o00)

> Phase 3 implementation task plan for the single confirmed Objective
> `o00-software-issue-assistant-product-baseline` (which now includes the merged LLM
> connection/model configuration scope, formerly `o01`).
>
> This plan is a planning artifact only. It defines the complete task set, dependency order,
> and acceptance coverage. It does not implement source code, generate test code, run tests,
> or produce execution evidence.

---

## 1. Objective and Confirmed Scope

**Objective:** [o00-software-issue-assistant-product-baseline](../../../formulation/objectives/o00-software-issue-assistant-product-baseline.md)

Deliver the complete product requirements baseline for Software Issue Assistant across six
functional areas — Auth, Settings, Files, Search, Feedback, and LLM Configuration — under the
confirmed OSS self-hosted constraints (React + TypeScript SPA, Python 3.12 + FastAPI, SQLite,
ChromaDB, admin-configurable OpenAI/Claude/Ollama providers, JWT sessions, user-configured
SMTP). Implementation phase splitting is performed here; the Objective and specifications are
not redefined.

The consolidated `srs` requirements baseline covers **70 Trace IDs** (43 FR + 8 NFR + 4 BA +
5 CON/UI/API/DATA + 10 LLM-related). This plan converts those into **22 independently
verifiable implementation tasks**, split by user-acceptable functionality (SRS §5.1 primary
split rule), not one-per-Trace-ID.

---

## 2. Task Set Overview

| #   | Task                                        | Area       | Complexity | Primary SDS/CAS anchor       |
| --- | ------------------------------------------- | ---------- | ---------- | ---------------------------- |
| t01 | Backend application skeleton                | Foundation | M          | CAS-MOD-003, CAS-INT-001     |
| t02 | Persistence & retrieval foundation          | Foundation | M          | CAS-CON-002, CAS-INT-004     |
| t03 | Frontend application shell                  | Foundation | M          | CAS-MOD-001, SDS-CMP (shell) |
| t04 | User login & JWT session                    | Auth       | M          | SDS-CMP-001                  |
| t05 | Authorization & protected routes            | Auth       | M          | SDS-CMP-002                  |
| t06 | Audit & security logging                    | Auth       | S          | CAS-CON-005                  |
| t07 | SMTP configuration & mail adapter           | Auth       | M          | CAS-INT-003                  |
| t08 | Account administration                      | Auth       | L          | SDS-CMP-003                  |
| t09 | LLM provider/model configuration & clients  | LLM Config | L          | SDS-CMP-010, CAS-INT-002/005 |
| t10 | LLM test connection & workflow blocking     | LLM Config | M          | SDS-FLOW-006, SDS-FLOW-007   |
| t11 | Personal settings                           | Settings   | M          | SDS-CMP-004                  |
| t12 | File upload & queue                         | Files      | M          | SDS-CMP-005 (intake)         |
| t13 | Upload processing & indexing pipeline       | Files      | L          | SDS-CMP-006                  |
| t14 | File list, detail & soft deletion           | Files      | M          | SDS-CMP-005 (lifecycle)      |
| t15 | Problem input & clarification               | Search     | M          | SDS-CMP-007                  |
| t16 | Retrieval & matching                        | Search     | M          | SDS-CMP-007 (retrieval)      |
| t17 | Structured answer, confidence & trace       | Search     | L          | SDS-CMP-008                  |
| t18 | Answer rating, tags & comments              | Feedback   | S          | SDS-CMP-009 (rating)         |
| t19 | AI self-evaluation & chat history           | Feedback   | M          | SDS-CMP-009 (eval/history)   |
| t20 | New Issue creation & enrichment             | Feedback   | M          | SDS-CMP-009 (enrichment)     |
| t21 | Retention & purge lifecycle                 | Cross-cut  | M          | CAS-CON-005, SDS-OPS-002     |
| t22 | Accessibility & consistent RAG presentation | Cross-cut  | M          | NFR-USE-001, NFR-USE-002     |

---

## 3. Dependency Graph

```
Foundation
  t01 backend-skeleton ─┐
  t02 persistence ──────┼──> (t02 depends on t01)
  t03 frontend-shell ───┘

Auth
  t04 login-session      depends: t01, t02, t03
  t05 authorization      depends: t04
  t06 audit-logging      depends: t02, t04
  t07 smtp-config         depends: t01, t05
  t08 account-admin      depends: t05, t06, t07

LLM Config
  t09 llm-config+clients depends: t02, t03, t05
  t10 test/blocking      depends: t09

Settings
  t11 personal-settings  depends: t03, t04

Files
  t12 upload-queue       depends: t03, t05, t02, t10
  t13 processing-pipeline depends: t12, t09, t02
  t14 file-list-delete   depends: t12, t13, t06

Search
  t15 input-clarification depends: t03, t05, t09, t10
  t16 retrieval          depends: t13, t02
  t17 answer-trace       depends: t15, t16, t09

Feedback
  t18 rating             depends: t17
  t19 self-eval-history  depends: t18, t09
  t20 new-issue          depends: t17, t19, t13

Cross-cutting
  t21 retention-purge    depends: t06, t14
  t22 a11y-rag-present   depends: t11, t14, t17, t20
```

No circular dependencies. Foundation → Auth/LLM → Features → Cross-cutting integration.

### Suggested execution waves (coarse, order-within-wave required)

Seven thematic waves for human-readable planning. Tasks **within** a wave may still depend on one
another (e.g. Wave 1 t02 depends on t01), so a runner must respect intra-wave order — these waves
are **not** safe for an unordered/parallel loop.

1. **Wave 1 (foundation):** t01, t02, t03
2. **Wave 2 (auth + LLM base):** t04, t05, t06, t09
3. **Wave 3 (admin + LLM runtime + settings):** t07, t08, t10, t11
4. **Wave 4 (files):** t12, t13, t14
5. **Wave 5 (search):** t15, t16, t17
6. **Wave 6 (feedback):** t18, t19, t20
7. **Wave 7 (cross-cutting integration):** t21, t22

---

## 3A. Loop-Safe Execution Stages

For a stage-by-stage runner that loops the tasks **inside a stage in any order (or in parallel)**,
every task in a stage must have all its dependencies satisfied by earlier stages — i.e. each stage
is an antichain (no intra-stage dependency). The minimum number of such stages equals the longest
dependency chain in §3:

```
t01 → t02 → t04 → t05 → t09 → t10 → t12 → t13 → t16 → t17 → t18 → t19 → t20 → t22   (14 nodes)
```

So the task set partitions into **14 loop-safe stages**. Run stages in order; within a stage,
`for task in stage: run(task)` is safe regardless of order.

| Stage | Tasks (intra-stage independent) | Theme                                   |
| ----- | ------------------------------- | --------------------------------------- |
| S01   | t01, t03                        | backend skeleton, frontend shell        |
| S02   | t02                             | persistence & retrieval                 |
| S03   | t04                             | login & session                         |
| S04   | t05, t06, t11                   | authorization, audit, personal settings |
| S05   | t07, t09                        | SMTP, LLM config & clients              |
| S06   | t08, t10                        | account admin, LLM test/blocking        |
| S07   | t12, t15                        | file upload, search input/clarification |
| S08   | t13                             | upload processing pipeline              |
| S09   | t14, t16                        | file list/delete, retrieval             |
| S10   | t17, t21                        | answer/trace, retention purge           |
| S11   | t18                             | answer rating                           |
| S12   | t19                             | AI self-evaluation & history            |
| S13   | t20                             | New Issue & enrichment                  |
| S14   | t22                             | accessibility & RAG presentation        |

Notes:

* Every stage above was checked to contain no intra-stage dependency (verified against §3).
* Max concurrency within any stage is 3 (S04). The graph is narrow and long — the critical path
  (14 nodes, largely foundation → LLM → files → search → feedback → cross-cutting) bounds the stage
  count, not the task total.
* Running fully sequentially (one task per stage) would use 22 stages; 14 is the minimum that keeps
  each stage loop-safe.

---

## 4. Acceptance Coverage Matrix

Each task maps to the SRS requirements it satisfies and the SDS/CAS anchors that govern it.
NFR/BA/CON items appear in the acceptance criteria of the tasks they constrain rather than as
standalone tasks, except retention (t21) and cross-screen UI consistency (t22), which are
observable behaviors not owned by a single feature.

| Task | SRS Trace IDs                                                                                                         | SDS / CAS anchors                                  |
| ---- | --------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------- |
| t01  | FR-API-001, NFR-SEC-001, NFR-PORT-001                                                                                 | CAS-MOD-003, CAS-INT-001, SDS-INT-001, SDS-ERR-001 |
| t02  | FR-DATA-001, CON-STACK-001, CON-DATA-001                                                                              | CAS-CON-002, CAS-INT-004, SDS-INT-002              |
| t03  | FR-UI-001, FR-SETTINGS-004, FR-SETTINGS-005, CON-UI-001                                                               | CAS-MOD-001, CAS-MOD-002, SDS-XCUT-004             |
| t04  | FR-AUTH-001, FR-AUTH-002, FR-AUTH-003, FR-AUTH-005, FR-AUTH-011, NFR-SEC-002                                          | SDS-CMP-001, CAS-MOD-004                           |
| t05  | FR-AUTH-004, FR-AUTH-006, FR-SETTINGS-007, NFR-SEC-001                                                                | SDS-CMP-002, CAS-CON-003                           |
| t06  | FR-AUTH-007, CON-DATA-001                                                                                             | CAS-CON-005, SDS-OPS-002                           |
| t07  | FR-AUTH-008, NFR-SEC-002, NFR-REL-001                                                                                 | CAS-INT-003, SDS-INT-004                           |
| t08  | FR-AUTH-009, FR-AUTH-010, FR-AUTH-011                                                                                 | SDS-CMP-003, CAS-MOD-004                           |
| t09  | FR-LLM-001, FR-LLM-002, FR-LLM-003, FR-LLM-004, FR-LLM-009, CON-LLM-001, NFR-LLM-001                                  | SDS-CMP-010, CAS-MOD-008, CAS-INT-002, CAS-INT-005 |
| t10  | FR-LLM-005, FR-LLM-006, FR-LLM-007, FR-LLM-008, BA-LLM-001                                                            | SDS-FLOW-006, SDS-FLOW-007, CAS-CON-007            |
| t11  | FR-SETTINGS-001, FR-SETTINGS-002, FR-SETTINGS-003, FR-SETTINGS-004, FR-SETTINGS-005, FR-SETTINGS-006, FR-SETTINGS-007 | SDS-CMP-004                                        |
| t12  | FR-FILES-001, FR-FILES-002, FR-FILES-005                                                                              | SDS-CMP-005, SDS-FLOW-002                          |
| t13  | FR-FILES-003, FR-FILES-006, NFR-PERF-001                                                                              | SDS-CMP-006, CAS-MOD-005                           |
| t14  | FR-FILES-004, FR-FILES-007, FR-FILES-008                                                                              | SDS-CMP-005, CAS-CON-005                           |
| t15  | FR-SEARCH-001, FR-SEARCH-002, FR-SEARCH-008                                                                           | SDS-CMP-007, CAS-CON-004                           |
| t16  | FR-SEARCH-003                                                                                                         | SDS-CMP-006/007, CAS-INT-004                       |
| t17  | FR-SEARCH-004, FR-SEARCH-005, FR-SEARCH-006, FR-SEARCH-007, BA-TRACE-001                                              | SDS-CMP-008                                        |
| t18  | FR-FEEDBACK-001, FR-FEEDBACK-002, FR-FEEDBACK-003                                                                     | SDS-CMP-009                                        |
| t19  | FR-FEEDBACK-004, FR-FEEDBACK-005                                                                                      | SDS-CMP-009, SDS-FLOW-004                          |
| t20  | FR-FEEDBACK-006, FR-FEEDBACK-007, FR-FEEDBACK-008, BA-FEEDBACK-001                                                    | SDS-CMP-009, CAS-MOD-007                           |
| t21  | CON-DATA-001, FR-AUTH-007, FR-FILES-008                                                                               | CAS-CON-005, SDS-FLOW-005, SDS-OPS-002             |
| t22  | NFR-USE-001, NFR-USE-002, NFR-REL-001, CON-UI-001                                                                     | SDS-XCUT-004, SDS-CMP (all UI)                     |

**Coverage check:** every SRS FR (AUTH 1-11, SETTINGS 1-7, FILES 1-8, SEARCH 1-8, FEEDBACK 1-8,
LLM 1-9, UI/API/DATA), every NFR, every BA, and every CON is claimed by at least one task.

---

## 5. Execution Constraints and Handoff Rules

* Each task carries the full execution chain: generate Execution Task Boundary → generate
  source code → generate test code → run test → produce evidence.
* Each task has one Execution Task Boundary at `docs/workflow/boundaries/o00-t{NN}-{slug}.md`
  and one evidence file at `docs/workflow/evidence/o00-t{NN}-{slug}.md` (append repeated runs).
* A task must not start before its dependencies are complete; no "handle later" placeholders.
* Backend authorization (CAS-CON-003 / NFR-SEC-001) is enforced in every backend task, not only
  in t05; t05 establishes the shared mechanism that other tasks consume.
* LLM-dependent workflows (t12 upload, t15/t17 search, t13 extraction, t19 self-eval) must honor
  the centralized blocked/unblocked determination from t10 (CAS-CON-007) — they must not
  reimplement the determination.
* UI tasks must satisfy their referenced `docs/design/*.html` contract; final cross-screen
  consistency and accessibility are verified in t22.
* Task Boundaries are `status: draft` until human confirmation; do not overwrite a confirmed
  Boundary.

---

## 6. Unresolved Questions / Planning Blockers

| #   | Question                                                                                                                                                          | Owner                    | Status              |
| --- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------ | ------------------- |
| 1   | Exact provider default model lists and update strategy are deferred to implementation within t09 per FR-LLM-009 / SDS/CAS.                                        | delivery-planner / admin | open (non-blocking) |
| 2   | Concrete API endpoint paths, DB schema, and ChromaDB collection schema are defined during t01/t02 implementation, not in this plan.                               | delivery-planner         | open (non-blocking) |
| 3   | Whether t22 (accessibility) should instead be folded into each UI task's acceptance criteria is a granularity choice; kept as a dedicated cross-screen task here. | human                    | open (non-blocking) |

No blocking questions. The specification chain (SRS/SDS/STS/CAS/CIS/CSS, all v0.2.0 confirmed)
is complete and stable enough for implementation.

---

## 7. Task Index

| Task | File                                                                               |
| ---- | ---------------------------------------------------------------------------------- |
| t01  | [t01-backend-app-skeleton.md](t01-backend-app-skeleton.md)                         |
| t02  | [t02-persistence-retrieval-foundation.md](t02-persistence-retrieval-foundation.md) |
| t03  | [t03-frontend-app-shell.md](t03-frontend-app-shell.md)                             |
| t04  | [t04-user-login-session.md](t04-user-login-session.md)                             |
| t05  | [t05-authorization-protected-routes.md](t05-authorization-protected-routes.md)     |
| t06  | [t06-audit-logging.md](t06-audit-logging.md)                                       |
| t07  | [t07-smtp-configuration.md](t07-smtp-configuration.md)                             |
| t08  | [t08-account-administration.md](t08-account-administration.md)                     |
| t09  | [t09-llm-provider-model-configuration.md](t09-llm-provider-model-configuration.md) |
| t10  | [t10-llm-test-connection-blocking.md](t10-llm-test-connection-blocking.md)         |
| t11  | [t11-personal-settings.md](t11-personal-settings.md)                               |
| t12  | [t12-file-upload-queue.md](t12-file-upload-queue.md)                               |
| t13  | [t13-upload-processing-pipeline.md](t13-upload-processing-pipeline.md)             |
| t14  | [t14-file-list-detail-deletion.md](t14-file-list-detail-deletion.md)               |
| t15  | [t15-problem-input-clarification.md](t15-problem-input-clarification.md)           |
| t16  | [t16-retrieval-matching.md](t16-retrieval-matching.md)                             |
| t17  | [t17-structured-answer-trace.md](t17-structured-answer-trace.md)                   |
| t18  | [t18-answer-rating.md](t18-answer-rating.md)                                       |
| t19  | [t19-ai-self-evaluation-history.md](t19-ai-self-evaluation-history.md)             |
| t20  | [t20-new-issue-enrichment.md](t20-new-issue-enrichment.md)                         |
| t21  | [t21-retention-purge-lifecycle.md](t21-retention-purge-lifecycle.md)               |
| t22  | [t22-accessibility-rag-presentation.md](t22-accessibility-rag-presentation.md)     |

---

## 8. Handoff

After human confirmation of this plan and the per-task Execution Task Boundaries, each task is
executed independently by the task execution workflow. The Software Engineer consumes one task
plus its Execution Task Boundary; the Quality Engineer verifies acceptance criteria and records
the task's evidence at `docs/workflow/evidence/o00-t{NN}-{slug}.md`.
