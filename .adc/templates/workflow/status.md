---
meta:
  type: status
  id: "status"
  title: "Development Status"
  status: "active"
  created: "YYYY-MM-DD"
  updated: "YYYY-MM-DD"
refs:
  primary: ".adc/status.md"
  related: []
relations:
  supersedes: []
  superseded_by: null
---

# Development Status

Use this template when creating or resetting `.adc/status.md`.

---

## Current State

| Field                             | Value |
| --------------------------------- | ----- |
| Current Intent                    |       |
| Current Objective                 |       |
| Current Task                      |       |
| Current Technical Objective (`o{NN}`) |       |
| Current Role                      |       |
| Progress                          |       |
| Resume Point                      |       |
| Next Action                       |       |

---

## Active References

| Artifact            | Path |
| ------------------- | ---- |
| Intent              |      |
| Objective           |      |
| Task                |      |
| Technical Goal      |      |
| Technical Intent    |      |
| Technical Interview |      |
| Technical Objective |      |
| UI Design           |      |
| Related Evidence    |      |

---

## Cross-Track Links

List pairs when a technical Objective (`o{NN}`) was branched off from, or is blocking, a
requirement-track item (`i{NN}`/`o{NN}`). Leave empty when there are none.

| Requirement Artifact | Technical Artifact | Relationship |
| -------------------- | ------------------ | ------------ |
|                      |                    |              |

---

## Resume Order

```text
1. README.md
2. AGENTS.md
3. CLAUDE.md                    # optional
4. .adc/status.md
5. .adc/memory.md
6. Current Intent
7. Current Objective
8. Current Task
9. UI Design References         # required for UI-related work
10. Project Context             # as required
11. Related Evidence            # as required
```

---

## Update Rules

- Replace outdated state instead of appending logs
- Keep this file focused on current runtime status
- Store durable discoveries in memory
- Store implementation results in evidence
- Keep the applicable `docs/design/` paths visible while UI work is active
