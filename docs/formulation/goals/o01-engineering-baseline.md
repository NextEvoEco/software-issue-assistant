---
meta:
  type: goal
  id: "o01-engineering-baseline"
  title: "Engineering Baseline: Toolchain, Testing, and Dependency Strategy"
  track: "technical"
  status: "confirmed"
  author: human user
  generate: AI Model
  owner_role: "technical-architect"
  source: "engineering baseline interview"
  created: "2026-08-27"
  updated: "2026-08-27"
refs:
  intent: "docs/formulation/intents/o01-engineering-baseline.md"
  objective: "docs/formulation/objectives/o01-engineering-baseline.md"
  primary: "docs/workflow/interviews/o01-engineering-baseline.md"
  related:
    - "docs/specs/cas.md"
    - "docs/specs/css.md"
    - "docs/workflow/tasks/o00/t01-foundation-infrastructure.md"
    - "docs/workflow/boundaries/o00-t01-foundation-infrastructure.md"
relations:
  supersedes: []
  superseded_by: null
---

# Goal: Engineering Baseline: Toolchain, Testing, and Dependency Strategy

---

## 1. Purpose

確立 Software Issue Assistant 的具體 engineering baseline：前端與後端的 package manager、
build tool、lint/format/type-check 工具、測試框架，以及依賴版本釘選策略。這個 goal 要解決的
架構議題，是把 CAS/SDS/CSS 已確認的技術方向（React + TypeScript SPA、Python 3.12 +
FastAPI、SQLite、ChromaDB、OpenAI API、JWT、SMTP）落實成具體、可執行的工具鏈決策，讓
`docs/workflow/tasks/o00/t01-foundation-infrastructure.md` 的 Execution Task Boundary 不再
因為工具鏈未定而被視為阻擋執行的 blocker。

---

## 2. Scope

### Covers

* 前端 package manager、build tool、type checker、lint/format 工具選擇。
* 後端 package manager、lint/format、type checker 選擇。
* 前端與後端的測試框架選擇（unit、integration、E2E）。
* 依賴版本釘選策略（exact pin vs range）。

### Does Not Cover

* CI/CD pipeline、部署腳本、容器化、hosting 決策——留待後續技術回合視需要另開。
* 具體 API endpoint、database schema——這些屬於 CIS/CSS 與後續 source 產生階段的責任。
* 產品需求或 UI 設計——不屬於本 goal 範圍。

---

## 3. Confirmed Decisions

* 前端 package manager 使用 `npm`（隨 Node.js 內建，符合 OSS self-hosted 最低安裝門檻）。
* 前端 build tool 使用 `Vite`。
* 前端 type checker 使用 TypeScript `strict` 模式。
* 前端 lint/format 使用 ESLint + Prettier。
* 後端 package manager 使用 `pip` + `requirements.txt`（同樣考量 self-hosted 最低安裝門檻，
  不引入 Poetry 或 uv）。
* 後端 lint/format 使用 `ruff`。
* 後端 type checker 使用 `mypy`（建議開啟）。
* 前端測試框架：`Vitest` + `Testing Library`（unit/integration）、`Playwright`（E2E）。
* 後端測試框架：`pytest` + FastAPI 的 `TestClient`/`httpx`。
* 依賴版本釘選策略：exact pin（前端 `package-lock.json`、後端 `requirements.txt` 明確版本
  號），不使用 range，以確保 self-hosted 部署的可重現性。

---

## 4. Artifact Chain

| Stage | Artifact | Path or Status |
| ----- | -------- | --------------- |
| Formulation | Goal | `docs/formulation/goals/o01-engineering-baseline.md`（本文件） |
| Formulation | Intent | `docs/formulation/intents/o01-engineering-baseline.md` |
| Formulation | Objective | `docs/formulation/objectives/o01-engineering-baseline.md` |
| Context | Engineering context | `docs/engineering/{architecture,stack,dependencies,conventions,repo-structure}.md` |
| Execution | 受影響任務 | `docs/workflow/tasks/o00/t01-foundation-infrastructure.md`（消費本 goal 的工具鏈決策） |

本技術 goal 不產生 requirement-track 的 SRS/SDS/CAS/CIS/CSS/STS 或 tasks；它只更新
`docs/engineering/` context 檔案，供既有的 requirement-track Objective `o00` 及其任務使用。

---

## 5. Success Condition

* [x] 前端與後端的 package manager、build tool、lint/format、type checker 均已確認。
* [x] 前端與後端的測試框架均已確認，並與 `docs/specs/sts.md` 的 Unit/Integration/E2E 三層對應。
* [x] 依賴版本釘選策略已確認。
* [x] `docs/engineering/architecture.md`、`stack.md`、`dependencies.md`、`conventions.md`、
      `repo-structure.md` 都已依本 goal 的 confirmed decisions 更新。
* [x] T01 Execution Task Boundary 因工具鏈未定而產生的 blocker 已解除。

---

## 6. Notes

本技術 objective 由 requirement-track Objective `o00` 執行前的三個 blocker之一觸發（另兩個
是 Objective `o00` 本身的人工確認與 T01 Boundary 的確認，兩者都需要使用者直接簽署，不由本
技術 objective 處理）。與 `docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md`
互相參照：`o00` 的技術約束（CAS/CSS 已確認的 stack）是本 goal 的輸入，本 goal 的工具鏈決策
則是 `o00` 底下 T01 任務可以開始執行的前提之一。
