---
meta:
  type: intent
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
  interview: "docs/workflow/interviews/o01-engineering-baseline.md"
  objective: "docs/formulation/objectives/o01-engineering-baseline.md"
  design: []
  tech:
    - "docs/engineering/architecture.md"
    - "docs/engineering/stack.md"
    - "docs/engineering/api.md"
    - "docs/engineering/testing.md"
relations:
  supersedes: []
  superseded_by: null
---

# Intent: Engineering Baseline: Toolchain, Testing, and Dependency Strategy

---

## 1. Original Request

> 在執行 `docs/workflow/tasks/o00/t01-foundation-infrastructure.md` 前，需要先解決三個
> blocker：Objective `o00` 未經人工確認、T01 Boundary 仍是草稿、`docs/engineering/` 五個
> 檔案仍是空白樣板（建置工具、套件管理器、測試框架、依賴版本都尚未決定）。使用者選擇先執行
> `/adc-interview engineering` 解決第三項。

---

## 2. Motivation

`docs/engineering/` 目前只是 template scaffold，沒有任何已確認的具體工具鏈決策。CAS 與
CSS 已經確認了技術方向層級的約束（React + TypeScript SPA、Python 3.12 + FastAPI、SQLite、
ChromaDB、OpenAI API、JWT、SMTP）與規劃結構，但「用什麼 package manager」「用什麼 build
tool」「用什麼測試框架」「依賴版本怎麼釘選」這些具體、會直接影響 T01 產生原始碼方式的決策
仍未確認。source 產生階段的規則明確要求「不得把 placeholder 當作實作決策」，因此 T01 在這些
決策確認前不應開始執行。

---

## 3. Known Constraints

- 系統定位為 OSS self-hosted、local-first，工具鏈選擇應降低使用者的安裝與部署複雜度。
- 前端技術方向已由 CAS/SDS 確認為 React + TypeScript SPA（`docs/specs/cas.md`
  `CAS-ARCH-001`、`CAS-CON-001`）。
- 後端技術方向已由 CAS/SDS 確認為 Python 3.12 + FastAPI REST API（同上）。
- 規劃結構已由 CSS 確認（`docs/specs/css.md` `PK-FE-001`、`PK-BE-001`–`PK-BE-004`），本次
  interview 的工具鏈決策必須與該結構相容。
- 測試框架選擇必須對應 `docs/specs/sts.md` 已定義的 Unit/Integration/E2E 三層。
- 技術背景與寫作基線位於 `docs/engineering/`（目前為空白樣板）。

---

## 4. Unknowns

無。使用者已在本次 interview 中對 B（前端工具鏈）、C（後端工具鏈）、D（測試框架）、
E（依賴版本釘選策略）四組問題逐一確認。

---

## 5. Notes

本 intent 只描述「確立 engineering baseline 工具鏈決策」這個意圖，不涉及 CI/CD、部署或
hosting 決策（留待後續技術回合視需要另開新的技術 Objective）。與觸發本次 interview 的
requirement-track Objective `o00` 及其 T01 任務保持交叉參照。
