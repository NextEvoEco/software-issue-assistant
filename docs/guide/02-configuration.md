# Configuration Guide

> **Template status:** structural scaffold, not published content. See
> [README.md](README.md) for the rules on filling `{placeholder}` markers with verified,
> real information. Do not invent variable names, defaults, or paths.

---

## Configuration Files Overview

> List every real config file the project reads, and where it lives. Generate this from
> the actual repository layout, not from what "should" exist.

```text
{project-root}/
├── {actual config file, e.g. .env}       # {what it configures}
├── {actual config file}                  # {what it configures}
└── {actual config directory}/            # {what it holds}
```

---

## Environment Variables

> One table per component that reads its own environment file. Every row must be backed
> by an actual read of the config-loading code (e.g. a settings module, `.env.example`,
> or equivalent) — not assumed defaults.

### {Component name} (`{path to its env file}`)

| Variable | Required | Default | Description |
| -------- | -------- | ------- | ------------ |
| `{NAME}` | Yes/No | `{value or "none"}` | {one line} |

**Getting a value for `{NAME}`:** {where to obtain it, e.g. a provider dashboard URL — only if it's a credential}

---

## External Service Setup

> Only include this section if the project depends on a third-party service (an LLM
> provider, managed database, object storage, etc.). Remove the section entirely if there
> is none.

### {Service name}

1. {sign-up / key-creation step}
2. {where to place the credential — reference the variable name from the table above}

**Cost / quota considerations:** {only if genuinely relevant; do not fabricate pricing}

---

## Storage / Data Paths

> Only include if the project persists data to disk or an external store. Document the
> actual default path and how to override it, sourced from the real code that sets it.

**Default path:** `{path}`

**Override:** {how a real operator changes this, with the exact config key or flag}

---

## Configuration Examples

> Provide realistic, complete examples — not fragments — for the environments the
> project actually supports.

### {Environment name, e.g. Local Development}

```bash
{full example config file content}
```

### {Environment name, e.g. Production}

```bash
{full example config file content}
```

---

## Security Notes

* Never commit real secrets. Confirm the actual `.gitignore` excludes the files listed
  above and reference it here.
* {Any other real, verified security-relevant configuration guidance — e.g. required file
  permissions, secret rotation policy. Omit generic advice that isn't specific to this
  project.}

---

## Troubleshooting

| Problem | Likely Cause | Solution |
| ------- | ------------ | -------- |
| {symptom} | {cause} | {fix} |

---

## Next Steps

1. Deploy the application → [Deployment Guide](03-deployment.md)
2. Learn how to use it → [User Guide](04-user-guide.md)

> Only link to files that exist. Add a line here when a new guide file is added
> (e.g. an API reference once one is written under `docs/technology/`).
