# Skill: Interview

**Trigger:** user starts a new request, asks to clarify requirements, or begins a new cycle
**Primary Roles:** Interviewer, PM

---

## Purpose

Clarify intent before planning and produce the inputs needed for objective definition.

---

## Reading Order

```text
1. README.md
2. AGENTS.md
3. CLAUDE.md                    # optional
4. .devflow/status.md
5. .devflow/memory.md
6. Existing intent, objective, or context files as needed
7. `.devflow/design/README.md` and relevant screens for UI requests
```

---

## Steps

### 1. Capture The Request

- identify the user need
- preserve the original motivation

### 2. Ask Clarifying Questions

Focus on:

- goal
- scope
- constraints
- success criteria
- open questions
- whether existing UI design is authoritative or is itself being changed

### 3. Summarize

- separate confirmed facts from unresolved items
- ask the user to confirm the summary

### 3a. Detect Technical Concerns

If a question or answer turns out to be about technical architecture — stack, structure,
storage, integrations, non-functional constraints — rather than a product requirement, do not
resolve it in this interview. Branch to
[skill-tech-interview.md](skill-tech-interview.md): create the next `a{NN}` technical round
alongside this intent/interview, and cross-reference both. See that skill's numbering rules
for how the round number is chosen and how the two tracks stay linked.

### 4. Write Artifacts

Create or update:

- an intent artifact
- an interview artifact
- an objective draft when clarification is sufficient

---

## Outputs

| Artifact                             | Purpose                                |
| ------------------------------------ | -------------------------------------- |
| `.devflow/intent/i{NN}-{slug}.md`    | original request record                |
| `.devflow/interview/i{NN}-{slug}.md` | clarified interview record             |
| `.devflow/objective/o{NN}-{slug}.md` | objective draft or confirmed objective |
