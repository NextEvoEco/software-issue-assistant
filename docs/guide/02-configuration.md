# Configuration Guide

Environment variables, secrets, external services, and storage configuration.

---

## Configuration Files Overview

```text
project-root/
├── src/backend/
│   ├── .env                  # Backend runtime configuration (not in git)
│   ├── .env.example          # Template for backend .env
│   ├── alembic.ini           # Database migration config
│   └── requirements.txt       # Python dependencies
├── src/frontend/
│   ├── .env                  # Frontend runtime config (optional)
│   ├── .env.example          # Template for frontend .env
│   └── package.json          # npm dependencies
└── docs/                     # This documentation
```

---

## Backend Configuration (`src/backend/.env`)

### Application Settings

| Variable        | Required | Default                    | Description                                         |
| --------------- | -------- | -------------------------- | --------------------------------------------------- |
| `APP_NAME`      | No       | `Software Issue Assistant` | Display name                                        |
| `APP_ENV`       | No       | `development`              | Environment: `development`, `staging`, `production` |
| `DEBUG`         | No       | `true`                     | Enable debug mode and verbose logging               |
| `API_V1_PREFIX` | No       | `/api`                     | API route prefix                                    |

### Database

| Variable       | Required | Default                        | Description                                    |
| -------------- | -------- | ------------------------------ | ---------------------------------------------- |
| `DATABASE_URL` | Yes      | `sqlite+aiosqlite:///./app.db` | SQLite (local) or PostgreSQL connection string |

**For SQLite (local development):**
```
DATABASE_URL=sqlite+aiosqlite:///./app.db
```

**For PostgreSQL (production):**
```
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/software_issue_assistant
```

### JWT Authentication

| Variable                      | Required | Default | Description                                  |
| ----------------------------- | -------- | ------- | -------------------------------------------- |
| `JWT_SECRET_KEY`              | Yes      | (none)  | Secret key for signing tokens (min 32 chars) |
| `JWT_ALGORITHM`               | No       | `HS256` | Signing algorithm                            |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | No       | `15`    | Access token TTL                             |
| `REFRESH_TOKEN_EXPIRE_DAYS`   | No       | `7`     | Refresh token TTL                            |

**Getting a value for `JWT_SECRET_KEY`:**

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

### Password Policy

| Variable                 | Required | Default | Description                                          |
| ------------------------ | -------- | ------- | ---------------------------------------------------- |
| `PASSWORD_MIN_LENGTH`    | No       | `12`    | Minimum password length                              |
| `PASSWORD_BCRYPT_ROUNDS` | No       | `12`    | Bcrypt hashing rounds (higher = slower, more secure) |
| `PASSWORD_HISTORY_COUNT` | No       | `5`     | Prevent reuse of last N passwords                    |

### Login Lockout

| Variable                | Required | Default | Description                    |
| ----------------------- | -------- | ------- | ------------------------------ |
| `LOGIN_MAX_ATTEMPTS`    | No       | `5`     | Failed attempts before lockout |
| `LOGIN_LOCKOUT_MINUTES` | No       | `15`    | Lockout duration in minutes    |

### CORS

| Variable       | Required | Default                                       | Description                     |
| -------------- | -------- | --------------------------------------------- | ------------------------------- |
| `CORS_ORIGINS` | No       | `http://localhost:3000,http://localhost:5173` | Comma-separated allowed origins |

### Rate Limiting

| Variable                    | Required | Default       | Description                      |
| --------------------------- | -------- | ------------- | -------------------------------- |
| `LOGIN_RATE_LIMIT`          | No       | `5/15minutes` | Login attempt rate limit         |
| `PASSWORD_RESET_RATE_LIMIT` | No       | `3/hour`      | Password reset requests per hour |
| `GENERAL_RATE_LIMIT`        | No       | `100/minute`  | General API rate limit           |

### HTTPS & Cookies

| Variable                    | Required | Default         | Description                                              |
| --------------------------- | -------- | --------------- | -------------------------------------------------------- |
| `FORCE_HTTPS`               | No       | `false`         | Redirect HTTP to HTTPS                                   |
| `COOKIE_SECURE`             | No       | `false`         | Require HTTPS for cookies (must be `true` in production) |
| `COOKIE_SAMESITE`           | No       | `strict`        | SameSite policy: `strict`, `lax`, `none`                 |
| `REFRESH_TOKEN_COOKIE_NAME` | No       | `refresh_token` | Name of refresh token cookie                             |

### LLM Providers

| Variable            | Required                     | Default  | Description                               |
| ------------------- | ---------------------------- | -------- | ----------------------------------------- |
| `OPENAI_API_KEY`    | Yes (or `ANTHROPIC_API_KEY`) | (none)   | OpenAI API key                            |
| `ANTHROPIC_API_KEY` | Yes (or `OPENAI_API_KEY`)    | (none)   | Anthropic API key                         |
| `LLM_PROVIDER`      | No                           | `openai` | Primary provider: `openai` or `anthropic` |

**Getting a value for LLM API keys:**
- OpenAI: [platform.openai.com/account/api-keys](https://platform.openai.com/account/api-keys)
- Anthropic: [console.anthropic.com](https://console.anthropic.com/)

### File Upload

| Variable                | Required | Default     | Description                  |
| ----------------------- | -------- | ----------- | ---------------------------- |
| `UPLOAD_DIR`            | No       | `./uploads` | Directory for uploaded files |
| `MAX_FILE_SIZE_MB`      | No       | `20`        | Maximum file size per upload |
| `MAX_FILES_PER_REQUEST` | No       | `5`         | Maximum files in one request |

---

## Frontend Configuration (`src/frontend/.env`)

Optional. Defaults work for local development.

| Variable            | Default                    | Description          |
| ------------------- | -------------------------- | -------------------- |
| `VITE_API_BASE_URL` | `http://localhost:8000`    | Backend API base URL |
| `VITE_APP_NAME`     | `Software Issue Assistant` | App title in header  |

---

## Storage & Data Paths

### Database File

**SQLite (default):**
- **Location:** `src/backend/app.db`
- **Override:** Set `DATABASE_URL` in `.env`

### Uploaded Documents

**Location:** `src/backend/uploads/`

**Override:** Set `UPLOAD_DIR` in `.env`

---

## Configuration Examples

### Local Development

**Backend** (`src/backend/.env`):

```bash
APP_NAME=Software Issue Assistant
APP_ENV=development
DEBUG=true
API_V1_PREFIX=/api
DATABASE_URL=sqlite+aiosqlite:///./app.db
JWT_SECRET_KEY=local-dev-secret-at-least-32-chars-minimum
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=15
REFRESH_TOKEN_EXPIRE_DAYS=7
PASSWORD_MIN_LENGTH=8
PASSWORD_BCRYPT_ROUNDS=10
PASSWORD_HISTORY_COUNT=3
LOGIN_MAX_ATTEMPTS=5
LOGIN_LOCKOUT_MINUTES=15
COOKIE_SECURE=false
COOKIE_SAMESITE=strict
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
LOGIN_RATE_LIMIT=10/15minutes
PASSWORD_RESET_RATE_LIMIT=5/hour
GENERAL_RATE_LIMIT=200/minute
FORCE_HTTPS=false
OPENAI_API_KEY=sk-your-test-key
LLM_PROVIDER=openai
UPLOAD_DIR=./uploads
MAX_FILE_SIZE_MB=20
MAX_FILES_PER_REQUEST=5
```

**Frontend** (`src/frontend/.env` — optional):

```bash
VITE_API_BASE_URL=http://localhost:8000
VITE_APP_NAME=Software Issue Assistant
```

### Production

**Backend** (use a secrets manager; never commit real values):

```bash
APP_NAME=Software Issue Assistant
APP_ENV=production
DEBUG=false
DATABASE_URL=postgresql+asyncpg://user:password@prod-db.example.com:5432/sia_prod
JWT_SECRET_KEY=<use-secrets-manager-or-rotate-regularly>
PASSWORD_BCRYPT_ROUNDS=14
LOGIN_MAX_ATTEMPTS=3
LOGIN_LOCKOUT_MINUTES=30
COOKIE_SECURE=true
COOKIE_SAMESITE=strict
CORS_ORIGINS=https://app.example.com,https://support.example.com
FORCE_HTTPS=true
OPENAI_API_KEY=<use-secrets-manager>
LLM_PROVIDER=openai
UPLOAD_DIR=/data/uploads
MAX_FILE_SIZE_MB=50
```

---

## Security Notes

* **Never commit `.env` with real secrets.** The `.gitignore` already excludes `src/backend/.env` and `src/frontend/.env`.
* **Rotate secrets regularly:** Use a secrets manager (e.g., AWS Secrets Manager, HashiCorp Vault, 1Password) in production.
* **HTTPS mandatory:** Set `COOKIE_SECURE=true` and `FORCE_HTTPS=true` in production.
* **Strong JWT keys:** Generate with `secrets.token_urlsafe(48)` (min 32 chars, 256 bits entropy).
* **Database permissions:** PostgreSQL user should have minimal permissions (create/read/write only on the app database, no other schemas).
* **API key rotation:** Rotate LLM API keys when staff changes or suspected exposure.

---

## Troubleshooting

| Problem                              | Likely Cause                                    | Solution                                                       |
| ------------------------------------ | ----------------------------------------------- | -------------------------------------------------------------- |
| `KeyError: 'JWT_SECRET_KEY'`         | Missing `.env` file or empty variable           | Copy `.env.example` to `.env` and fill in real values          |
| `CORS error from frontend`           | `CORS_ORIGINS` doesn't include frontend URL     | Add frontend origin to `CORS_ORIGINS` (comma-separated)        |
| `sqlite: database is locked`         | Another process accessing DB                    | Stop all running backends; delete `app.db` to start fresh      |
| `OpenAI API key rejected`            | Invalid or expired key                          | Verify key format and try a fresh one from platform.openai.com |
| `Password too short` error on signup | `PASSWORD_MIN_LENGTH` is higher than user input | Adjust `PASSWORD_MIN_LENGTH` or ask user for longer password   |

---

## Next Steps

1. Deploy the application → [Deployment Guide](03-deployment.md)
2. Learn how to use it → [User Guide](04-user-guide.md)
