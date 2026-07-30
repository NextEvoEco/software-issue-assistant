# Contributing

How to set up, develop, test, and submit changes to Software Issue Assistant.

---

## Before You Start

There is no formal Code of Conduct yet. Assume standard open-source norms: respectful collaboration, constructive feedback, and technical merit. If you have concerns, reach out to the maintainer.

---

## Development Environment Setup

Follow the [Installation Guide](../guide/01-installation.md) to get the project running locally. This section covers contributor-specific extras only.

### Pre-Commit Hooks (Recommended)

Set up Git hooks to catch issues before committing:

```bash
cd project-root

# Backend: Install pre-commit hook for Python
cd src/backend
pip install pre-commit
pre-commit install

# Frontend: Install pre-commit hook for TypeScript
cd ../frontend
npm install husky
npx husky install
```

Optional: Configure `.pre-commit-config.yaml` to run `black`, `flake8`, `mypy` on Python files, and `eslint` on TypeScript files.

### IDE Setup

**Backend (VSCode):**

```json
{
  "python.linting.enabled": true,
  "python.linting.flake8Enabled": true,
  "python.linting.mypyEnabled": true,
  "python.formatting.provider": "black",
  "[python]": {
    "editor.formatOnSave": true,
    "editor.defaultFormatter": "ms-python.python"
  }
}
```

**Frontend (VSCode):**

```json
{
  "eslint.enable": true,
  "prettier.enable": true,
  "[typescript]": {
    "editor.defaultFormatter": "esbenp.prettier-vscode",
    "editor.formatOnSave": true
  }
}
```

---

## Coding Standards

### Backend (Python)

Style rules are enforced by tools, not prose:

- **Formatter:** `black` — run `black src/backend/`
- **Linter:** `flake8` — run `flake8 src/backend/`
- **Type checker:** `mypy` — run `mypy src/backend/`
- **Import sorter:** `isort` — run `isort src/backend/`

Config files:
- `src/backend/pyproject.toml` — black, isort, mypy config
- `src/backend/.flake8` — flake8 rules

**Summary:**
- Line length: 88 characters (black default)
- Type hints: Required on all function signatures
- Docstrings: One-liner for most functions; multi-line only for complex logic
- Naming: `snake_case` for functions/variables, `PascalCase` for classes

### Frontend (TypeScript)

Style rules are enforced by tools:

- **Linter:** `eslint` — run `npm run lint`
- **Formatter:** `prettier` — run `npm run format`
- **Type checker:** TypeScript — run `npm run type-check`

Config files:
- `.eslintrc.json` — ESLint rules
- `.prettierrc` — Prettier formatting

**Summary:**
- No explicit quotes; prettier enforces single quotes
- Semicolons: Required
- Trailing commas: Always
- Type annotations: Required on exports; inferred locally
- Component naming: `PascalCase`, files match component name

---

## Branching & Commit Conventions

**Branch naming:** `<type>/<description>`

- `feat/` — New feature (e.g., `feat/multi-language-support`)
- `fix/` — Bug fix (e.g., `fix/cors-header-missing`)
- `docs/` — Documentation only
- `refactor/` — Code restructuring (no behavior change)
- `test/` — Test additions or fixes
- `chore/` — Dependencies, tooling, CI/CD

**Commit message format:** Conventional Commits

```
<type>(<scope>): <subject>

<body (optional)>
```

Examples:

- `feat(chat): add streaming response support`
- `fix(auth): prevent JWT token reuse`
- `docs(api): update file upload endpoint details`
- `test(feedback): add rating idempotency test`

**Scope examples:** `chat`, `auth`, `feedback`, `api`, `frontend`, `backend`, `db`

---

## Testing Requirements

All changes must pass these checks before opening a pull request:

### Backend

```bash
cd src/backend

# Run all tests
pytest

# Run with coverage
pytest --cov=app tests/

# Run specific test
pytest tests/unit/test_auth.py::test_login_with_valid_credentials

# Type check
mypy app/

# Code formatting
black --check app/
flake8 app/
isort --check-only app/
```

### Frontend

```bash
cd src/frontend

# Run all tests
npm test

# Run with coverage
npm run test:coverage

# Type check
npm run type-check

# Lint
npm run lint

# Format check
npx prettier --check src/
```

### Both

```bash
# Quick sanity check before pushing
cd src/backend && pytest -q && cd ../frontend && npm run type-check
```

---

## Pull Request Process

1. **Create an issue** for non-trivial changes (bugs, features). Small fixes (typos, comments) don't need an issue.

2. **Branch from `main`** (or a release branch if backporting):
   ```bash
   git checkout -b feat/my-feature
   ```

3. **Make your changes** and commit with Conventional Commits:
   ```bash
   git commit -m "feat(chat): add streaming response support"
   ```

4. **Push and open a PR**:
   ```bash
   git push origin feat/my-feature
   ```

5. **PR checklist:**
   - [ ] Commit message follows Conventional Commits
   - [ ] Tests pass locally (`pytest` + `npm test`)
   - [ ] Code formatted (`black`, `prettier`)
   - [ ] Type checks pass (`mypy`, `npm run type-check`)
   - [ ] No console warnings or errors
   - [ ] Updated docs (if feature-facing)

6. **Approval:** At least one maintainer review required. CI must be green.

7. **Merge:** Maintainer merges after approval.

---

## Issue Reporting Guidelines

### Bug Reports

Include:

- **Title:** One-line description (e.g., "Login fails with special characters in password")
- **Steps to reproduce:** Exact steps; include sample data if relevant
- **Expected behavior:** What should happen
- **Actual behavior:** What happened instead
- **Environment:** OS, Python/Node version, browser (if frontend)
- **Logs:** Any error messages or stack traces
- **Screenshot:** If UI-related

### Feature Requests

Include:

- **Title:** One-line description
- **Problem:** What user need does this solve?
- **Proposed solution:** Rough idea (not required; maintainer can discuss)
- **Alternatives:** Any workarounds currently available?
- **Impact:** How many users would benefit?

---

## Release Process

**Not yet defined.** When the project reaches v1.0, a release process will be documented (semantic versioning, CHANGELOG, GitHub Releases, etc.).
