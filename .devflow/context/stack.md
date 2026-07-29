# Technology Stack Context

## Purpose

Use this file to record the confirmed technology stack for the project.

## When To Fill

Fill this file once languages, frameworks, runtimes, or infrastructure choices are known.
Do not guess. Add only confirmed stack decisions.

**Maintained by:** the Architect role, through
[skill-tech-interview.md](../skills/skill-tech-interview.md). Update this file only from a
confirmed technical-track decision (`a{NN}`), and cite the source objective per entry.

**Current source:** `.devflow/goal/g0-technical-stack.md` — the pre-track technical
baseline established before this numbering scheme existed. Not yet re-issued as `a01`;
the technical track's own numbering begins at `a01` for the next new decision made
through the skill above.

## Suggested Sections

### Languages

- Python 3.12 (backend)
- TypeScript (frontend)

### Frameworks And Libraries

- React — frontend SPA
- FastAPI — backend REST API

### Runtime And Tooling

{Not yet confirmed beyond the language/framework choices above — no manifest files exist
yet to source exact tool versions from. Fill in once `requirements.txt`/`pyproject.toml`
and `package.json` exist.}

### Storage And Infrastructure

- ChromaDB — vector retrieval
- SQLite — structured storage

### Stack Constraints

Decisions confirmed in `g0-technical-stack.md`, to be treated as settled unless
explicitly revisited in a later technical round:

- frontend remains a React SPA rather than a server-rendered frontend
- backend remains a FastAPI-based REST API
- vector retrieval uses ChromaDB in the rebuild baseline
- structured application data uses SQLite in the rebuild baseline
- OpenAI API is the default LLM and embedding provider
