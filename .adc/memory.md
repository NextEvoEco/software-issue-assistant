# Execution Memory

This file stores durable, non-obvious facts that should survive across sessions.

Use it for information that is important to remember but does not belong in `status.md`, a task file, or an evidence file.

---

## When To Write Here

Add an entry when you discover:

- a confirmed constraint that is easy to forget
- a recurring caveat
- a repository behavior not obvious from filenames alone
- a handoff note useful to future AI sessions
- a durable UI design decision or approved deviation not obvious from `docs/design/`

Do not use this file for:

- current task progress
- general project overview that belongs in context files
- implementation evidence that belongs in evidence artifacts

---

## Entry Format

Add new entries at the top using this structure:

```text
## YYYY-MM-DD - Short Title

- Type: constraint | caveat | handoff | decision | other
- Scope: {what part of the project this affects}
- Detail: {the durable fact}
- Source: {how this was learned}
```

---

## 2026-08-29 - Feedback Persists; Ordinary Chat Does Not

- Type: constraint
- Scope: T07 feedback/New Issue and any later analytics
- Detail: `POST /api/feedback` stores rating (stars × 2 = 10-point), tags, comment, query,
  answer summary, and self-eval state. `AiProvider.evaluate_answer` returning `None` or raising
  still keeps the feedback (`self_eval_status=failed`). New Issue uses only the 15 Problem Trace
  fields plus query/answer/evidence, then calls T05 `FileLifecycleService.intake` as markdown
  `Issue`. Workflow status `linked` is metadata, not a RAG field. Chat History reads feedback
  records only. Playwright seed deletes `feedback_records` and `new_issues`. Upload filenames
  must be unique across E2E specs because seed runs once per suite.
- Source: T07 execution, 2026-08-29

## 2026-08-29 - Problem Trace Search Is Stateless And Lexical

- Type: constraint
- Scope: T06 search and T07 feedback that scores answers
- Detail: Home route `/` is Problem Trace Search (rail label Search, not Workspace).
  `POST /api/search` is stateless; the frontend sends `messages` and optional
  `skip_clarification`. Retrieval uses token overlap against Chroma documents, then SQLite
  `all_chunks()` if the vector query is empty. Hash embeddings remain non-semantic, so tests
  and E2E questions must share tokens with indexed chunk text. API answer state is
  `low_confidence` (underscore). Playwright locators for a source filename in the trace need
  `.first()` because every covered field repeats the file name. Ordinary chat is not stored
  on the backend; T07 may persist only feedback / New Issue records.
- Source: T06 execution, 2026-08-29

## 2026-08-29 - File Intake Uses Heuristic Extraction And Hash Embeddings

- Type: constraint
- Scope: T05 file pipeline and T06 search/index consumption
- Detail: Problem Trace fragments are extracted with a heading/`field_id:` heuristic in
  `app.domain.extraction`, not a live OpenAI call. Chroma collection `evidence_chunks` is written
  with explicit SHA-256 hash embeddings (`HashEmbeddingFunction`) so tests never download the
  default ONNX model. Soft delete is recoverable for 30 days and purge-eligible at 90 days; purge
  deletes local bytes, SQLite chunks, and vector ids. File list is owner-scoped for `user` role;
  admin lists all files. Dialog CSS `z-index` must stay above the file-detail drawer (40 vs 21).
  Playwright seed deletes `uploaded_files` and `evidence_chunks`.
- Source: T05 execution, 2026-08-29


- Type: constraint
- Scope: T04 and any later feature that reads profile, locale, theme, or avatar
- Detail: `GET`/`PUT /api/settings` and avatar routes take no user id. Ownership is the
  session identity. `PersonalSettingsService` still rejects a mismatched `subject_id` with
  `ownership_denied`. Language and theme React contexts live in `src/frontend/shared/` so
  feature modules can call `useLanguage` / `useTheme` without importing `@app` (ESLint
  `no-restricted-imports`). Playwright seed deletes `user_preferences` and `audit_events`
  between runs.
- Source: T04 execution, 2026-08-28

## 2026-08-28 - SMTP Adapter Must Not Import Persistence

- Type: constraint
- Scope: T03 SMTP wiring and any later mail work
- Detail: `src/backend/app/adapters/smtp_mailer.py` may depend on `core` and `domain`
  only. Credentials are applied from the composition root via `use_credentials()`.
  Importing persistence from the adapter fails `test_layering.py`. GET `/api/admin/smtp`
  never returns the password; the public shape uses `password_configured`. The last
  remaining active admin cannot be demoted or deactivated. Playwright admin forbidden
  checks use `operator.e2e@example.com` because `viewer.lee@example.com` is locked by
  the auth E2E worker.
- Source: T03 execution, 2026-08-28

## 2026-08-28 - Backend Must Run On The Project Venv, Not System Python

- Type: constraint
- Scope: every backend task (T01-T07), local execution, test commands
- Detail: This machine has two interpreters. System `python` is 3.13.11
  (`C:\Programs\Python313`), which violates `CAS-CON-001` (Python 3.12). Python 3.12.10 was
  installed via winget to
  `C:\Users\user\AppData\Local\Programs\Python\Python312\python.exe` and the project venv at
  `.venv` was created from it. Always run backend commands through `.venv\Scripts\python.exe`
  (or `py -3.12`), never bare `python`.
- Source: discovered during `/adc-loop task --objective o00` precondition validation, 2026-08-28

## 2026-08-28 - TypeScript Is Pinned Below Latest Because Of typescript-eslint

- Type: caveat
- Scope: frontend dependency upgrades
- Detail: `typescript` is pinned to `6.0.3` rather than the latest `7.0.2`, because
  `typescript-eslint@8.68.0` declares a peer range of `>=4.8.4 <6.1.0`. Installing TypeScript 7
  produces an `ERESOLVE` failure against the ESLint tooling confirmed in `o01`. Revisit only
  when typescript-eslint ships a release supporting TypeScript 7.
- Source: npm ERESOLVE during T01 execution, 2026-08-28

## 2026-08-28 - Layer Direction Is Enforced By A Test, Not Only By Documentation

- Type: handoff
- Scope: every backend task
- Detail: `src/backend/tests/test_layering.py` encodes `CAS-ARCH-003` as a machine-readable
  `ALLOWED_LAYER_IMPORTS` table and statically scans every module's imports. It also confines
  `sqlite3`, `chromadb`, `openai`, and `smtplib` to `adapters/` and `persistence/`. A new module
  that breaks the layering fails the suite. Treat a failure there as a design signal; extend the
  table only when a specification change authorizes it.
- Source: T01 execution, 2026-08-28

## 2026-08-10 - Specification Requirements Baseline Has Two Routes

- Type: decision
- Scope: Specification Phase, downstream generation, planning, impact analysis, and traceability
- Detail: The front of Specification Phase selects exactly one requirements baseline route:
  consolidated SRS (`srs`) owned by System Analyst, or the complete role-split set owned by
  Requirements Facilitator (Functional Requirements / `FR-*`), Technical Architect
  (Non-Functional Requirements / `NFR-*`), and Product Manager (Business Analysis / `BA-*`).
  SDS, STS, task planning, impact analysis, and RTM must preserve the selected route and
  must not mix SRS with role-split artifacts.
- Source: user clarification

## 2026-07-29 - Technical Track Uses Objective-Style Paths

- Type: constraint
- Scope: goal, intent, interview, objective, and task artifacts
- Detail: Technical-track artifacts do not use a separate ID prefix. They use standard
  Objective-style `o{NN}` paths for goal, intent, interview, objective, and any Phase 3
  task artifacts under `docs/workflow/tasks/o{NN}/`. The technical track is identified by
  metadata (`track: technical`), owner role, references, and content boundary. The
  Technical Architect role and `.adc/skills/interview/engineering.md` own the rules. If a
  requirement-track interview surfaces a technical concern, branch off the next technical
  `o{NN}` Objective rather than resolving architecture questions inside the requirement
  interview, and cross-reference both artifacts.
- Source: user instruction

## 2026-07-29 - UI Design Source Of Truth

- Type: constraint
- Scope: UI planning, implementation, review, and verification
- Detail: For UI-related work, read `docs/design/README.md` and the relevant screen files in `docs/design/`. Treat them as the implementation contract unless an objective or task explicitly records an approved deviation.
- Source: user instruction

## 2026-08-10 - Interview Stages Split By Baseline Responsibility

- Type: decision
- Scope: interview dispatch, technical roles, specification generation, review, and loops
- Detail: The role-split specification interviews use `sba`, `sfr`, and `snfr`. The former
  technical stage is split into `engineering`, which initializes confirmed
  `docs/engineering/` context on a technical `o{NN}` Objective, and `snfr`, which clarifies measurable
  role-split Non-Functional Requirements. SRS remains a separate consolidated route. Task and
  test loops must select exactly one complete baseline route and must not mix SRS with SBA/SFR/SNFR.
- Source: user clarification
