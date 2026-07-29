# Goal: {Title}

**ID:** g{N}-{slug} (requirement track) | a{NN}-{slug} (technical track)
**Track:** requirement | technical
**Date:** YYYY-MM-DD
**Status:** draft | confirmed | superseded
**Roadmap Ref:** `.devflow/goal/roadmap.md` or "not applicable"
**Interview Ref:** `.devflow/interview/{ID}-{slug}.md` or "not yet created"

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
> content for `.devflow/context/` files. For a requirement goal, these become the framing
> for downstream objectives.

* {Decision 1}
* {Decision 2}

---

## 4. Downstream Artifacts

| Artifact                               | Path                                                                         |
| -------------------------------------- | ---------------------------------------------------------------------------- |
| Intent                                 | `.devflow/intent/{ID}-{slug}.md`                                             |
| Interview                              | `.devflow/interview/{ID}-{slug}.md`                                          |
| Objective                              | `.devflow/objective/{ID}-{slug}.md`                                          |
| Tasks                                  | `.devflow/tasks/{ID}/t{NN}-{slug}.md`                                        |
| Context updates (technical track only) | {which `.devflow/context/*.md` files this goal affects, or "not applicable"} |

---

## 5. Success Condition

> How do we know this goal is fulfilled?

* [ ] {Testable condition}

---

## 6. Cross-Track Reference

> Fill in only when this goal was spun off from, or gave rise to, an artifact on the other
> track. Leave both fields as "none" for a goal established independently (e.g. at project
> initialization).

**Originating artifact:** {e.g. `i08` if this technical goal was spun off mid-interview, or "none"}
**Related artifacts:** {other `g`/`a`/`i`/`o` IDs a reader should know about, or "none"}
