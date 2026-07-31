# Installation Guide

Get the project running locally from an empty machine.

---

## System Requirements

### Backend (Python API)

* **Runtime**: Python 3.12+ (3.13 on Windows requires additional setup for vector DB)
* **Operating System**: Windows, macOS, Linux
* **Memory / Disk**: 1 GB free disk for SQLite database and uploads

### Frontend (React SPA)

* **Runtime**: Node.js 18+ with npm 9+
* **Browser support**: Chrome, Firefox, Safari, Edge (latest versions)

### External Services

* **OpenAI API** — required for chat and embedding — [get API key](https://platform.openai.com/account/api-keys)
* **Anthropic API** — optional alternative LLM provider — [get API key](https://console.anthropic.com/)
* **ChromaDB** — optional vector database (requires Python 3.12, not yet available for 3.13 on Windows)

---

## Prerequisites

### Python

```bash
python --version
```

Requires Python 3.12 or 3.13. Install from [python.org](https://www.python.org/downloads/).

### Node.js & npm

```bash
node --version
npm --version
```

Requires Node.js 18+ and npm 9+. Install from [nodejs.org](https://nodejs.org/).

### Git

```bash
git --version
```

Install from [git-scm.com](https://git-scm.com/downloads).

---

## Get The Source

```bash
git clone https://github.com/spark-tsai/software-issue-assistant.git
cd software-issue-assistant
```

---

## Install Dependencies

### Backend

```bash
cd src/backend
pip install -r requirements.txt
```

This installs:

* **fastapi** — async web framework
* **sqlalchemy** — database ORM
* **openai** — LLM provider (required)
* **anthropic** — alternate LLM provider (optional)
* **pydantic** — data validation
* **pytest** — testing framework
* **chromadb** — vector database (optional; separate install: `pip install -r requirements-vector.txt`)

**Verify:**

```bash
python -c "import fastapi; print(fastapi.__version__)"
```

Expected output: `0.115.6` or similar.

### Frontend

```bash
cd src/frontend
npm install
```

This installs:

* **React 18** — UI framework
* **Vite** — build tool
* **React Router** — client-side routing
* **TanStack Query** — server state management
* **Zustand** — client state management
* **Vitest** — testing framework

**Verify:**

```bash
npm run type-check
```

Expected output: No TypeScript errors.

---

## Configure Environment

Before running the project, create an environment file. See the
[Configuration Guide](02-configuration.md) for the full list of variables.

Minimum to get started — **Backend** (`src/backend/.env`):

```bash
APP_NAME=Software Issue Assistant
APP_ENV=development
DEBUG=true
DATABASE_URL=sqlite+aiosqlite:///./app.db
JWT_SECRET_KEY=your-secret-key-at-least-32-chars
OPENAI_API_KEY=sk-your-openai-key
```

Generate a strong `JWT_SECRET_KEY`:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

---

## Verify Installation

### Backend

```bash
cd src/backend
pytest --co -q
```

Expected output: Lists available tests (20+ tests).

Then run a quick smoke test:

```bash
python -m pytest tests/unit/ -v -k "test_" --maxfail=1
```

Expected output: At least one test passes.

### Frontend

```bash
cd src/frontend
npm run type-check
npm run build
```

Expected output:
- No TypeScript errors
- Build output: `dist/` directory created

### Full System

Start both services:

**Terminal 1 — Backend:**

```bash
cd src/backend
fastapi dev app/main.py --reload
```

Expected output:
```
Uvicorn running on http://127.0.0.1:8000
```

**Terminal 2 — Frontend:**

```bash
cd src/frontend
npm run dev
```

Expected output:
```
Local: http://localhost:5173/
```

Open [http://localhost:5173](http://localhost:5173) in your browser. You should see the login page.

---

## Troubleshooting

| Problem                                          | Likely Cause                       | Solution                                                                                 |
| ------------------------------------------------ | ---------------------------------- | ---------------------------------------------------------------------------------------- |
| `ModuleNotFoundError: No module named 'fastapi'` | Backend dependencies not installed | `cd src/backend && pip install -r requirements.txt`                                      |
| `sqlite: database is locked`                     | Another process holds the DB       | Stop all backends; delete `app.db`; restart                                              |
| `CORS error when frontend calls API`             | CORS origins misconfigured         | Check `CORS_ORIGINS` in `.env` includes frontend URL                                     |
| `npm: command not found`                         | Node.js not installed              | Install from [nodejs.org](https://nodejs.org/)                                           |
| `Python 3.13 + ChromaDB error`                   | Native build dependency missing    | Use Python 3.12, or skip ChromaDB for now                                                |
| `OpenAI API key rejected`                        | Invalid or expired key             | Get a fresh key from [platform.openai.com](https://platform.openai.com/account/api-keys) |

---

## Next Steps

After installation completes:

1. Configure the application → [Configuration Guide](02-configuration.md)
2. Deploy the system → [Deployment Guide](03-deployment.md)
3. Learn how to use it → [User Guide](04-user-guide.md)
