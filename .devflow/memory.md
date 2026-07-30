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
- a durable UI design decision or approved deviation not obvious from `.devflow/design/`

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

## Entries

## 2026-07-30 - Prefer Dependency Rate Limits Over SlowAPI Decorators

- Type: caveat
- Scope: FastAPI auth rate limiting
- Detail: SlowAPI `@limiter.limit` decorators broke FastAPI request body/dependency injection (422 treating `body`/`db` as query params). Use `Depends(rate_limit(spec))` from `app.core.rate_limit` instead. Keep CORS/security headers middleware separate.
- Source: o01/t07-t08 debugging on Windows/Python 3.13

## 2026-07-30 - Bcrypt Verify Cannot Meet Sub-10ms Budget

- Type: constraint
- Scope: auth password verification performance acceptance
- Detail: With PASSWORD_BCRYPT_ROUNDS=12, verify_password typically takes ~150-300ms on this machine. The original task criterion "verify < 10ms" is incompatible with bcrypt cost; keep verify under the login budget (< 500ms) instead. Token verification (JWT decode) remains the sub-10ms target.
- Source: o01/t02 unit performance test

## 2026-07-30 - Python 3.13 Local Env And Chromadb Split

- Type: caveat
- Scope: backend dependency installation on Windows
- Detail: Local machine currently has Python 3.13 only. Original pins (FastAPI 0.104 / Pydantic 2.5 / ChromaDB 0.4.x) lack compatible wheels and fail without MSVC. Core `requirements.txt` was bumped for 3.13; chromadb moved to `requirements-vector.txt` because `chroma-hnswlib` needs Visual C++ Build Tools. Preferred stack remains Python 3.12 + ChromaDB 0.4.x when available.
- Source: t01 dependency install failure on Windows

## 2026-07-29 - Technical Track Uses A Separate Shared Round Number

- Type: constraint
- Scope: goal, intent, interview, objective, and task artifacts
- Detail: DevFlow has two parallel numbered tracks. Requirement track: `g{N}` (goal),
  `i{NN}` (intent + interview, shared), `o{N}` (objective), `t{NN}` (task, nested under
  `tasks/o{N}/`). Technical track: `a{NN}` is one shared round number used across goal,
  intent, interview, AND objective for a single technical decision cycle (tasks nested
  under `tasks/a{NN}/`). The technical track is owned by the Architect role and driven by
  `.devflow/skills/skill-tech-interview.md`, which is also the source of truth for the
  full numbering rules — read it before creating or incrementing an `a{NN}` round. If a
  requirement-track interview surfaces a technical concern, branch off the next `a{NN}`
  alongside it rather than resolving architecture questions inside the requirement
  interview, and cross-reference both artifacts.
- Source: user instruction

## 2026-07-29 - UI Design Source Of Truth

- Type: constraint
- Scope: UI planning, implementation, review, and verification
- Detail: For UI-related work, read `.devflow/design/README.md` and the relevant screen files in `.devflow/design/`. Treat them as the implementation contract unless an objective or task explicitly records an approved deviation.
- Source: user instruction
