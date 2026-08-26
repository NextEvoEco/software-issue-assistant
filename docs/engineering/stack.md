# Technology Stack

> **Language:** en
> **Status:** template scaffold, not completed documentation.

---

## Writing Method

- List only technologies that exist in source files, dependency manifests, lockfiles, or runtime configuration.
- Include exact versions when they are pinned or discoverable.
- Separate runtime dependencies from development tools.
- Do not include speculative choices.
- Mark missing manifests or undecided versions as `Pending implementation`.

---

## Languages And Runtimes

### {language-or-runtime}

- **Version:** `{version}`
- **Used for:** {component or purpose}
- **Source:** `{manifest or config path}`
- **Support notes:** {compatibility, minimum version, or upgrade policy}

---

## Frameworks And Libraries

### {dependency-name}

- **Version:** `{version}`
- **Type:** {runtime | development | test}
- **Used for:** {purpose}
- **Source:** `{manifest path}`
- **Notes:** {why it is needed, special configuration, or upgrade risk}

---

## Package And Build Tools

### {tool-name}

- **Version:** `{version}`
- **Used for:** {purpose}
- **Source:** `{manifest or config path}`
- **Notes:** {commands, generated outputs, or setup requirements}

---

## Storage And Data Services

### {storage-name}

- **Version:** `{version}`
- **Data stored:** {data category}
- **Source:** `{source path}`
- **Notes:** {schema ownership, persistence, migration, backup, or retention detail}

---

## External Services

### {service-name}

- **Used for:** {purpose}
- **Configuration:** `{env var or config path}`
- **Notes:** {credentials, environments, limits, fallback behavior, or ownership}

---

## Environment Variables

### `{ENV_VAR}`

- **Required:** {yes | no}
- **Used by:** {component}
- **Description:** {description}
- **Example:** `{example value or placeholder}`

---

## Version Support Policy

{Supported versions, upgrade policy, and compatibility expectations.}

---

## Upgrade Risks

- {Dependency, runtime, or service upgrade risk and mitigation.}
