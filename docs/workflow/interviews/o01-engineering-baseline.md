---
meta:
  type: interview
  id: "o01-engineering-baseline"
  title: "Engineering Baseline Interview: Toolchain, Testing, and Dependency Strategy"
  category: "interview-engineering"
  target: "engineering"
  requirements_baseline: "not_applicable"
  track: "technical"
  status: "clarified"
  source: "user request + cas + css"
  author: human user
  generate: AI Model
  created: "2026-08-27"
  updated: "2026-08-27"
  owner_role: "technical-architect"
refs:
  target: "docs/engineering/"
  boundary: null
  primary: "docs/formulation/intents/o01-engineering-baseline.md"
  related:
    - "docs/specs/cas.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
    - "docs/workflow/tasks/o00/t01-foundation-infrastructure.md"
relations:
  supersedes: []
  superseded_by: null
---

# Interview: Engineering Baseline — Toolchain, Testing, and Dependency Strategy

---

## 1. Goal Of This Interview

> What uncertainty is this interview trying to remove?

確立 Software Issue Assistant 具體的工具鏈決策（package manager、build tool、
lint/format/type-check 工具、測試框架、依賴版本釘選策略），解除 T01 Execution Task
Boundary 因工具鏈未定而無法開始執行的其中一個 blocker。

---

## 2. Context

> What does the interviewer need to know before asking questions?

- `docs/engineering/` 目前只有 `architecture.md`、`api.md`、`stack.md`、`testing.md` 四個
  空白 template scaffold，沒有 `dependencies.md`、`conventions.md`、`repo-structure.md`。
- CAS（`docs/specs/cas.md`）與 SDS 已確認技術方向層級約束：React + TypeScript SPA、
  Python 3.12 + FastAPI REST API、SQLite、ChromaDB、OpenAI API、JWT、使用者自配 SMTP。
- CSS（`docs/specs/css.md`）已確認規劃結構：`frontend/src/{app,features,shared}/`、
  `backend/app/{api,core,domain,services,adapters,persistence}/`。
- STS（`docs/specs/sts.md`）已定義 Unit/Integration/E2E 三層測試規格（`STS-TC-UNIT-*`、
  `STS-TC-INT-*`、`STS-TC-E2E-*`），測試框架選擇需與此對應。
- 沒有既有的 technical `o{NN}` artifact，本次是初次的 Engineering Baseline Interview，
  技術 Objective 編號為 `o01`。

---

## 3. Questions And Answers

### Q1（B）：前端工具鏈

**Question：** 前端 package manager、build tool、type checker、lint/format 工具要選什麼？

**Reason：** CAS/SDS 只確認了 React + TypeScript SPA 這個框架層級方向，尚未決定具體工具鏈；
T01 需要這些決策才能建立實際可執行的專案骨架。

**Answer：** package manager 用 `npm`；build tool 用 `Vite`；type checker 用 TypeScript
`strict` 模式；lint/format 用 ESLint + Prettier。

**Answered by：** user

**Status：** answered

---

### Q2（C）：後端工具鏈

**Question：** 後端 package manager、lint/format、type checker 要選什麼？

**Reason：** 同 Q1，CAS/SDS 只確認 Python 3.12 + FastAPI 框架層級方向，尚未決定具體工具鏈。

**Answer：** package manager 用 `pip` + `requirements.txt`（不用 Poetry 或 uv）；lint/format
用 `ruff`；type checker 用 `mypy`（建議開啟）。

**Answered by：** user

**Status：** answered

---

### Q3（D）：測試框架

**Question：** 前端與後端的測試框架要選什麼，才能對應 STS 已定義的 Unit/Integration/E2E
三層？

**Reason：** STS 已經定義了測試規格，但沒有指定具體 test framework/tooling（依 STS Boundary
規則，STS 本身不得指定工具）；T01 及後續任務需要這個決策才能實際產生測試碼。

**Answer：** 前端用 `Vitest` + `Testing Library`（unit/integration）+ `Playwright`（E2E）；
後端用 `pytest` + FastAPI 的 `TestClient`/`httpx`。

**Answered by：** user

**Status：** answered

---

### Q4（E）：依賴版本釘選策略

**Question：** 依賴版本要用 exact pin 還是 range？

**Reason：** OSS self-hosted 部署通常沒有集中式依賴更新流程，版本策略會直接影響可重現性與
支援負擔。

**Answer：** 採 exact pin（前端 `package-lock.json`、後端 `requirements.txt` 明確版本號），
不使用 range。

**Answered by：** user

**Status：** answered

---

## 4. Confirmed Facts

- 前端：`npm` + `Vite` + TypeScript `strict` + ESLint + Prettier。
- 後端：`pip` + `requirements.txt` + `ruff` + `mypy`。
- 測試：前端 `Vitest` + `Testing Library` + `Playwright`；後端 `pytest` +
  `TestClient`/`httpx`。
- 依賴版本策略：exact pin，不使用 range。
- 以上決策與既有 CAS/SDS/CSS/STS 內容相容，不需要修改任何 specification 或其 Boundary。

---

## 5. Remaining Unknowns

- 無。B/C/D/E 四組問題皆已由使用者明確確認。

---

## 6. Outcome

> What can happen next?

**Result：** ready_for_objective

四組工具鏈決策皆已確認，可以據此撰寫技術 Objective `o01`，並更新
`docs/engineering/architecture.md`、`stack.md`、新建 `dependencies.md`、`conventions.md`、
`repo-structure.md`。更新後，T01 Execution Task Boundary 因工具鏈未定而產生的 blocker
即可視為解除；另兩個 blocker（Objective `o00` 的人工確認、T01 Boundary 本身的確認）仍需要
使用者另行處理。

---

## 7. Notes

本次 interview 只涵蓋工具鏈、測試框架與依賴版本策略；CI/CD、部署腳本、hosting 等營運面決策
故意排除在本次範圍外，留待後續技術回合視需要另開新的技術 Objective 處理。
