# Dependencies Context

## Purpose

Use this file to record important project dependencies that AI should be aware of.

## When To Fill

Fill this file when dependency choices, critical integrations, or version constraints are confirmed.

**Maintained by:** the Architect role, through
[skill-tech-interview.md](../skills/skill-tech-interview.md). Update this file only from a
confirmed technical-track decision (`a{NN}`), and cite the source objective per entry.

**Current source:** `.devflow/goal/g0-technical-stack.md` — the pre-track technical
baseline established before this numbering scheme existed. Not yet re-issued as `a01`;
the technical track's own numbering begins at `a01` for the next new decision made
through the skill above.

## Suggested Sections

### Core Dependencies

- React — frontend framework
- FastAPI — backend framework
- ChromaDB — vector store client
- SQLite — structured storage (standard library / driver, not yet pinned)

{No manifest files exist yet. Replace this list with the real dependency set, including
versions, once `requirements.txt`/`pyproject.toml` and `package.json` exist.}

### External Services

- OpenAI API — required for embeddings and answer generation; internet connectivity
  required

### Version Constraints

{Not yet confirmed — no manifests exist to pin versions from.}

### Upgrade Risks

{Not yet known.}

### Notes

Changing the embedding model later requires rebuilding existing vectors — do not mix
embedding dimensions/semantics within one ChromaDB collection (carried over from prior
project notes; re-verify once the indexing pipeline is actually implemented).
