# Technology Stack

Languages, frameworks, dependencies, and why they were chosen.

---

## Languages & Runtimes

| Language       | Version        | Used For                                                        |
| -------------- | -------------- | --------------------------------------------------------------- |
| **Python**     | 3.12+          | Backend API, async workers, document parsing, LLM orchestration |
| **TypeScript** | 5.3+           | Frontend SPA, type safety across UI and API calls               |
| **Node.js**    | 18+            | npm package management, Vite build tooling                      |
| **SQL**        | PostgreSQL 12+ | Production data persistence (SQLite for local dev)              |

---

## Frameworks & Key Libraries

### Backend (Python)

| Library                       | Version | Why                                                                     |
| ----------------------------- | ------- | ----------------------------------------------------------------------- |
| **FastAPI**                   | 0.115.6 | Async web framework; excellent OpenAPI docs; Pydantic integration       |
| **Uvicorn**                   | 0.32.1  | ASGI server; production-grade with auto-reload for dev                  |
| **SQLAlchemy**                | 2.0.36  | ORM for database schema; async support; migrations via Alembic          |
| **Alembic**                   | 1.14.0  | Database migrations; version control for schema changes                 |
| **Pydantic**                  | 2.10.3  | Data validation and serialization; integrates with FastAPI              |
| **python-jose[cryptography]** | 3.3.0   | JWT token generation and verification                                   |
| **passlib[bcrypt]**           | 1.7.4   | Password hashing with bcrypt                                            |
| **OpenAI**                    | 1.57.4  | Official OpenAI API client (embeddings, chat completions)               |
| **Anthropic**                 | 0.40.0  | Anthropic API client (alternative LLM provider)                         |
| **PyPDF**                     | 5.1.0   | Extract text from PDF documents                                         |
| **chromadb**                  | 0.4.x   | Vector database for semantic search (optional; Python 3.12 recommended) |
| **pytest**                    | 8.3.4   | Unit and integration testing                                            |
| **pytest-asyncio**            | 0.24.0  | Async test support                                                      |

### Frontend (React TypeScript)

| Library                    | Version | Why                                                   |
| -------------------------- | ------- | ----------------------------------------------------- |
| **React**                  | 18.2.0  | UI component framework; stable and widely used        |
| **React Router**           | 6.20.0  | Client-side routing (login, dashboard, chat, history) |
| **TypeScript**             | 5.3.3   | Type safety; catches errors at compile time           |
| **Vite**                   | 5.0.8   | Build tool; fast HMR, optimized production builds     |
| **TanStack Query**         | 5.28.0  | Server state management; caching, refetching, sync    |
| **Zustand**                | 4.4.5   | Lightweight client state (UI state, user context)     |
| **Axios**                  | 1.6.2   | HTTP client for API calls                             |
| **React i18next**          | 14.0.0  | Internationalization (multi-language support)         |
| **Vitest**                 | 1.0.4   | Fast unit test runner (Vite-native)                   |
| **@testing-library/react** | 14.1.2  | React component testing utilities                     |
| **ESLint**                 | 8.55.0  | Linting for code quality                              |
| **Prettier**               | 3.1.0   | Code formatting                                       |

### Build & Dev Tools

| Tool    | Version | Purpose                                   |
| ------- | ------- | ----------------------------------------- |
| **npm** | 9+      | Package manager for frontend dependencies |
| **pip** | 3.12+   | Package manager for backend dependencies  |
| **Git** | 2.30+   | Version control                           |

---

## Infrastructure & Tooling

| Tool               | Purpose                                                   |
| ------------------ | --------------------------------------------------------- |
| **Docker**         | (Planned) Containerization for reproducible deployments   |
| **GitHub Actions** | (Planned) CI/CD for automated testing and deployment      |
| **PostgreSQL**     | Production database (SQLite for local development)        |
| **ChromaDB**       | Vector database for semantic search (optional)            |
| **OpenAI API**     | LLM provider for embeddings and chat completions          |
| **Anthropic API**  | Alternative LLM provider for diversity and resilience     |
| **Nginx**          | (Planned) Reverse proxy for HTTPS and static file serving |
| **Let's Encrypt**  | (Planned) Free HTTPS certificates via certbot             |

---

## Version Support Policy

### Python

- **Supported:** Python 3.12 (recommended), Python 3.13 (available; vector DB constraints)
- **Not supported:** Python < 3.12

### Node.js

- **Supported:** Node 18 LTS and above
- **Not supported:** Node < 18

### Browsers (Frontend)

- **Supported:** Latest versions of Chrome, Firefox, Safari, Edge
- **Not supported:** IE 11, older Safari (< 12)

---

## Alternatives Considered

* **FastAPI over Django REST Framework** — FastAPI is async-first, has better OpenAPI docs, and faster development cycle. Django is heavier and more suited for monolithic apps.

* **SQLAlchemy + Alembic over direct SQL** — ORM ensures type safety and portability (can swap PostgreSQL ↔ SQLite easily). Direct SQL would require manual migration management.

* **Pydantic over dataclasses** — Pydantic has built-in validation, serialization, and JSON schema generation. Dataclasses lack these features.

* **ChromaDB over Pinecone/Weaviate** — ChromaDB is open-source and runs locally (no cloud dependency). Pinecone/Weaviate add latency and cost for a small-scale system.

* **React over Vue / Svelte** — React has the largest ecosystem, most job market demand, and easiest to integrate with third-party UI libraries. Vue and Svelte are lighter but less proven at scale.

* **TanStack Query over Redux** — TanStack Query handles server state automatically (caching, refetching, sync). Redux is complex for this use case and requires manual server sync.

* **Zustand over Recoil / Jotai** — Zustand is simpler, smaller bundle, and easier to debug. Recoil and Jotai are more powerful but add complexity for simple local state.

* **TypeScript over JavaScript** — TypeScript catches errors early, improves IDE autocomplete, and makes refactoring safer. The compiler overhead is negligible in modern build tools.

* **Vite over Webpack** — Vite is faster (instant HMR), has simpler config, and produces smaller bundles. Webpack is more flexible but overkill for this SPA.

* **OpenAI + Anthropic (multi-provider)** — Dual-provider approach reduces vendor lock-in, enables cost comparison, and provides fallback if one API has issues. Single-provider would be cheaper but riskier.
