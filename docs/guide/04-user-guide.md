# User Guide

> **Template status:** structural scaffold, not published content. See
> [README.md](README.md) for the rules on filling `{placeholder}` markers with verified,
> real information. Describe the actual UI/CLI as it exists — do not describe planned
> features as if they are shipped.

---

## Overview

{Two to three sentences describing what the product actually does today, written for
someone who has never used it. Pull the description from the real README, not from
aspirational goals.}

**Target Users:** {who this is actually built for}

---

## Getting Started

### Access The Application

**URL / entry point:** `{real local URL or CLI invocation}`

{If the product has multiple pages/screens/routes, list them here in a table:}

| Screen | Route / Command | Purpose |
| ------ | ---------------- | ------- |
| {name} | `{route}` | {one line} |

---

## Core Features

> One `##` subsection per real, shipped, user-facing feature. Derive this list from the
> actual UI/CLI surface — walk through the running application before writing this
> section. Delete this instruction once real feature sections replace it.

### {Feature name}

**What it does:** {one line}

**Steps:**

1. {real step}
2. {real step}

**Example:** {a real example, run against the actual system, with real (non-sensitive)
sample input/output}

---

## Example Workflow

> One realistic end-to-end scenario stringing multiple features together, as an actual
> user would use them in sequence.

```text
1. {step}
2. {step}
3. {step}
```

---

## Tips and Best Practices

* {a real, verified tip — not generic advice}

---

## Troubleshooting

> User-facing issues only (things an end user would hit) — not developer/operator issues,
> which belong in [Deployment Guide](03-deployment.md).

| Problem | Likely Cause | Solution |
| ------- | ------------ | -------- |
| {symptom} | {cause} | {fix} |

---

## Next Steps / Getting Help

* Installation problems → [Installation Guide](01-installation.md)
* Configuration questions → [Configuration Guide](02-configuration.md)
* {Where to file a bug/feature request, once that channel is decided}

> Only link to files that exist. Add a line here when a new guide file is added.
