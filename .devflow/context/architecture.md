# Architecture Context

## Purpose

Use this file to describe the system architecture that AI should understand before making structural changes.

## When To Fill

Fill this file when the project architecture becomes known.
If architecture is still undecided, keep the headings and leave the details blank.

**Maintained by:** the Architect role, through
[skill-tech-interview.md](../skills/skill-tech-interview.md). Update this file only from a
confirmed technical-track decision (`a{NN}`), and cite the source objective per entry.
See [.devflow/memory.md](../memory.md) for the requirement-track vs. technical-track
numbering rules.

**Current source:** `.devflow/goal/g0-technical-stack.md` — the pre-track technical
baseline established before this numbering scheme existed. Not yet re-issued as `a01`;
the technical track's own numbering begins at `a01` for the next new decision made
through the skill above.

## Suggested Sections

### System Overview

The rebuilt system is a document/problem-trace RAG assistant: a React SPA frontend talking
to a FastAPI REST backend, which indexes uploaded documents into ChromaDB and answers
questions with cited, evidence-traceable responses using the OpenAI API.

### Major Components

Expected major code areas (per `g0-technical-stack.md`; not yet implemented — verify
against actual source before treating as current):

**Frontend**
- application shell
- upload page or upload panel
- file list page
- search and consultation page
- citation and evidence display components

**Backend**
- API entrypoint
- upload API
- file list API
- indexing pipeline
- retrieval services
- answer generation services
- feedback and issue APIs (later versions)

### Data Flow

{Not yet confirmed in enough detail to record. Fill in once the upload -> index ->
retrieve -> answer -> cite pipeline is actually implemented.}

### Integration Points

- OpenAI API — embeddings and chat/answer generation (see `dependencies.md`)

### Architectural Constraints

- the project should remain locally runnable before any production deployment concerns
  are introduced (`g0-technical-stack.md`)
- prefer simple, locally runnable architecture over speculative abstraction
