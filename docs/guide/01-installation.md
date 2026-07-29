# Installation Guide

> **Template status:** structural scaffold, not published content. See
> [README.md](README.md) for the rules on filling `{placeholder}` markers with verified,
> real information. Do not invent commands, versions, or paths.

> Goal of this document: get a new contributor or operator from "empty machine" to
> "the project runs locally" with no prior context.

---

## System Requirements

> List what actually must be true on the host machine before installing, grouped by
> component. Pull versions from real manifest files (e.g. `pyproject.toml`,
> `requirements.txt`, `package.json`, `go.mod`) — never guess a minimum version.

### {Component A — e.g. Backend / API / CLI}

* **Runtime**: {language + minimum verified version}
* **Operating System**: {supported OS list}
* **Memory / Disk**: {only include if there is a known real constraint; omit otherwise}

### {Component B — e.g. Frontend / Web Client}

* **Runtime**: {language + minimum verified version}
* **Package Manager**: {name + minimum version}
* **Browser support**: {only if relevant}

### External Services

> Only list services the project genuinely calls out to (a specific LLM API, a managed
> database, an object store, etc.). Say "None" if there are none yet.

* {Service name} — {what it's used for} — {"required" or "optional, for X"}

---

## Prerequisites

> One subsection per tool a developer must install before touching the repo. Each must
> include a version-check command that actually works.

### {Tool name}

```bash
{version check command}
```

If missing, install from {official source link}.

---

## Get The Source

```bash
git clone {actual repository URL}
cd {actual directory name}
```

---

## Install Dependencies

> One `##` subsection per installable component (backend, frontend, CLI, etc.). Only
> include components that actually exist in the repository today. Delete this note once
> real subsections replace it.

### {Component name}

```bash
{real install command, e.g. pip install -r requirements.txt, npm install}
```

This installs:

* {key dependency} — {one-line purpose, pulled from the real manifest}
* {key dependency} — {one-line purpose}

**Verify:**

```bash
{a real command that proves the install worked, e.g. an import check or --version flag}
```

---

## Configure Environment

> Do not duplicate the full environment variable reference here — link to it.

Before running the project, set the required environment variables. See the
[Configuration Guide](02-configuration.md) for the full list and defaults.

Minimum to get started:

```bash
{the smallest .env or config snippet needed to boot the system}
```

---

## Verify Installation

> Give a concrete, minimal smoke test that proves the install succeeded end to end —
> not just "it compiled." Prefer a real command over a subjective "check that it looks
> right."

```bash
{startup command}
```

Expected result: {what a correct run actually outputs, verified by running it}

---

## Troubleshooting

> Table format keeps this scannable. Only include problems that have actually been hit
> and solved — do not pre-emptively invent failure modes.

| Problem | Likely Cause | Solution |
| ------- | ------------ | -------- |
| {symptom} | {cause} | {fix, as a command where possible} |

---

## Next Steps

After installation completes:

1. Configure the application → [Configuration Guide](02-configuration.md)
2. Deploy the system → [Deployment Guide](03-deployment.md)
3. Learn how to use it → [User Guide](04-user-guide.md)

> Only link to files that exist. Add a line here when a new guide file is added.
