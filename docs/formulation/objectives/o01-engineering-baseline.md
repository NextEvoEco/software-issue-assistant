---
meta:
  type: objective
  id: "o01-engineering-baseline"
  title: "Engineering Baseline: Toolchain, Testing, and Dependency Strategy"
  track: "technical"
  status: "confirmed"
  author: human user
  generate: AI Model
  owner_role: "technical-architect"
  source: "goal + interview"
  created: "2026-08-27"
  updated: "2026-08-27"
refs:
  goal: "docs/formulation/goals/o01-engineering-baseline.md"
  intent: "docs/formulation/intents/o01-engineering-baseline.md"
  interview: "docs/workflow/interviews/o01-engineering-baseline.md"
  primary: "docs/workflow/interviews/o01-engineering-baseline.md"
  related:
    - "docs/specs/cas.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
    - "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/tasks/o00/t01-foundation-infrastructure.md"
relations:
  supersedes: []
  superseded_by: null
---

# Objective: Engineering Baseline: Toolchain, Testing, and Dependency Strategy

---

## 1. Goal

解決 requirement-track Objective `o00` 執行前三個 blocker 之一：`docs/engineering/` 五個
檔案仍是空白樣板，建置工具、套件管理器、測試框架、依賴版本都尚未決定。這是現在值得處理的
事，因為 `docs/workflow/tasks/o00/t01-foundation-infrastructure.md` 的 Execution Task
Boundary 已經草擬完成、依賴 CAS/CSS 已確認的技術方向，唯獨欠缺具體工具鏈決策才能實際開始
產生原始碼。

---

## 2. Background

CAS（`docs/specs/cas.md`）與 SDS 已確認框架層級的技術方向：React + TypeScript SPA、
Python 3.12 + FastAPI REST API、SQLite、ChromaDB、OpenAI API、JWT、使用者自配 SMTP。
CSS（`docs/specs/css.md`）已確認規劃結構。但「用什麼 package manager」「用什麼 build
tool」「用什麼測試框架」「依賴版本怎麼釘選」這些會直接影響 T01 如何產生原始碼的具體決策，
在 `docs/engineering/` 中仍是 template scaffold，沒有任何已確認內容。本 objective 承接
`docs/formulation/goals/o01-engineering-baseline.md` 與
`docs/workflow/interviews/o01-engineering-baseline.md`，把訪談中確認的四組決策
（B 前端工具鏈、C 後端工具鏈、D 測試框架、E 依賴版本策略）落實為 `docs/engineering/` 的
confirmed 內容。

---

## 3. Scope

### In Scope

* 前端 package manager（`npm`）、build tool（`Vite`）、type checker（TypeScript
  `strict`）、lint/format（ESLint + Prettier）的確認與記錄。
* 後端 package manager（`pip` + `requirements.txt`）、lint/format（`ruff`）、type checker
  （`mypy`）的確認與記錄。
* 前端測試框架（`Vitest` + `Testing Library` + `Playwright`）與後端測試框架（`pytest` +
  `TestClient`/`httpx`）的確認與記錄，並對應 STS 已定義的 Unit/Integration/E2E 三層。
* 依賴版本釘選策略（exact pin）的確認與記錄。
* 更新 `docs/engineering/architecture.md`、`stack.md`；新建 `dependencies.md`、
  `conventions.md`、`repo-structure.md`。

### Out of Scope

* CI/CD pipeline、部署腳本、容器化、hosting 決策——留待後續技術回合視需要另開新的技術
  Objective。
* 具體 API endpoint、database schema、原始碼——這些屬於 T01 執行階段的責任，不在本 objective
  範圍。
* Requirement-track Objective `o00` 本身的人工確認，以及 T01 Execution Task Boundary 本身
  的確認——這兩項需要使用者直接處理，不由本技術 objective 代為決定。

---

## 4. Constraints

| Type | Constraint |
| ---- | ---------- |
| Deployment | 系統定位為 OSS self-hosted、local-first，工具鏈選擇必須降低使用者安裝與部署複雜度。 |
| Frontend | 已確認 React + TypeScript SPA 為框架方向（來自 CAS/SDS）。 |
| Backend | 已確認 Python 3.12 + FastAPI REST API 為框架方向（來自 CAS/SDS）。 |
| Structure | 工具鏈決策必須與 CSS 已確認的規劃結構相容。 |
| Testing | 測試框架選擇必須對應 STS 已定義的 Unit/Integration/E2E 三層。 |
| Reproducibility | 依賴版本採 exact pin，不使用 range。 |

---

## 5. Success Criteria

* [x] 前端與後端的 package manager、build tool、lint/format、type checker 均已確認並記錄於
      `docs/engineering/stack.md`。
* [x] 前端與後端的測試框架均已確認並記錄於 `docs/engineering/testing.md`，且與
      `docs/specs/sts.md` 的三層測試對應。
* [x] 依賴版本釘選策略已確認並記錄於 `docs/engineering/dependencies.md`。
* [x] `docs/engineering/repo-structure.md` 已依 CSS 規劃結構與確認的工具鏈建立。
* [x] `docs/engineering/conventions.md` 已記錄 lint/format/type-check 慣例。
* [ ] T01 Execution Task Boundary 因工具鏈未定而產生的 blocker，經使用者確認本 objective 後
      視為解除（此項需使用者在 T01 Boundary 自身的確認流程中一併處理）。

---

## 6. Open Questions

| # | Question | Owner | Status |
| - | -------- | ----- | ------ |
| 1 | 無。訪談中 B/C/D/E 四組問題皆已由使用者明確確認，CI/CD 與 hosting 決策刻意排除在本 objective 範圍外，不視為阻擋項。 | Human / AI | resolved |

---

## 7. Confirmation

**Confirmed by:** user
**Confirmed at:** 2026-08-27

> Signature: 使用者在 `/adc-interview engineering` 訪談中對 B（前端工具鏈）、C（後端工具鏈）、
> D（測試框架）、E（依賴版本釘選策略）四組問題逐一明確回覆「同意」，確認本 objective 的全部
> In Scope 決策。
