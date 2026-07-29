# Deployment Guide

> **Template status:** structural scaffold, not published content. See
> [README.md](README.md) for the rules on filling `{placeholder}` markers with verified,
> real information. Do not invent flags, service files, or infrastructure that has not
> actually been built.

---

## Deployment Options

> List only the deployment paths that actually exist or are actually planned. Do not list
> a container/cloud path just because it is common — mark it "not yet supported" instead
> of inventing config for it.

1. **{Local Deployment}** — {one line}
2. **{Option, e.g. Container Deployment}** — {one line, or "Not yet supported"}
3. **{Option, e.g. Managed / Cloud Deployment}** — {one line, or "Not yet supported"}

---

## Local Deployment

> Step-by-step, real commands, one subsection per component that must be started.

### Start {Component name}

```bash
{real startup command}
```

**Verify it's running:**

```bash
{real health-check command}
```

Expected result: {actual output, verified}

### Running Everything Together

> Summarize the full set of processes needed for a working local deployment, in the order
> they must start.

{ordered list of terminals/processes and what runs in each}

---

## Container Deployment

> Only fill this in once real Dockerfiles / compose files exist in the repository. Until
> then, leave this section stating that and do not paste illustrative Dockerfile content
> that isn't actually used — a reader will copy it and it will not work.

**Status:** {"Not yet supported" or a pointer to the real Dockerfile/compose paths}

---

## Production Deployment

> Only document a production setup that has actually been used or explicitly designed.
> Each subsection should map to a real, run process — not a generic "how one might do it."

### Process Management

{real process manager config, e.g. systemd unit, verified to work}

### Reverse Proxy / TLS

{real reverse proxy config, if applicable}

### Environment-Specific Build/Config

{how a production build differs from local, with real commands}

---

## Health Checks & Monitoring

| Check | Command | Expected Result |
| ----- | ------- | ---------------- |
| {name} | `{real command}` | {real expected output} |

---

## Backup & Recovery

> Only include if the project persists data that needs backing up. State "Not applicable"
> otherwise.

**What to back up:** {real paths}

**Backup command:**

```bash
{real command}
```

**Restore command:**

```bash
{real command}
```

---

## Troubleshooting

| Problem | Likely Cause | Solution |
| ------- | ------------ | -------- |
| {symptom} | {cause} | {fix} |

---

## Deployment Checklist

### Pre-Deployment

* [ ] {real, verifiable check}

### Post-Deployment

* [ ] {real, verifiable check}

---

## Next Steps

1. Learn how to use the deployed system → [User Guide](04-user-guide.md)

> Only link to files that exist. Add a line here when a new guide file is added.
