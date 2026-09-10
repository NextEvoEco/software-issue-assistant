---
meta:
  type: task
  id: "o01-t01-gap-analysis"
  title: "Frontend Gap Analysis — frontend/src/ ↔ docs/design/ 差異調查"
  track: "technical"
  status: "completed"
  complexity: "S"
  estimated_duration: "0.5 day"
  source: "o01-task-plan"
  author: human user
  generate: AI Model
  created: "2026-09-10"
  updated: "2026-09-10"
  owner_role: "software-engineer"
refs:
  goal: "docs/formulation/goals/g01-frontend-style-conformance.md"
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  requirements_baseline: "srs"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  execution_boundary: "docs/workflow/boundaries/o01-t01-gap-analysis.md"
  evidence: "docs/workflow/evidence/o01-t01-gap-analysis.md"
  primary: "docs/design/components.html"
  related:
    - "docs/design/dark/_dark.css"
    - "docs/design/App.html"
    - "docs/workflow/tasks/o01/plan.md"
relations:
  depends_on: []
  supersedes: []
  superseded_by: null
---

# Task: Frontend Gap Analysis — frontend/src/ ↔ docs/design/ 差異調查

> This is an Implementation Task. Its Execution Task Boundary is at
> `docs/workflow/boundaries/o01-t01-gap-analysis.md`.

---

## 1. Purpose

讀取並分析現有 `frontend/src/` 的 CSS 架構、樣式實作與設計契約（`docs/design/`）之間的差距，以便後續任務（t02～t09）能在明確的現況基礎上執行，而非憑假設。本任務不寫任何程式碼；它輸出一份 gap report，記錄：CSS 架構現狀、需要替換的樣式、需要新增的 token、與設計契約的差異清單，以及 t02 所需的 CSS 架構選型決策。

---

## 2. Boundary

### In Scope

* 讀取 `frontend/src/` 的 CSS 檔案（CSS Modules、global styles、Tailwind 設定等）
* 識別現有 CSS token 或硬編碼色彩的使用情況
* 識別現有字型設定（DM Sans bundle 或 CDN 引用）
* 識別目前是否存在 ThemeManager、LocaleManager、FontLoader 等模組
* 識別元件 CSS 中物理方向屬性（padding-left/right 等）的使用情況
* 決定 CSS 架構選型（CSS Modules / global / 混用），作為 t02 的設計前提
* 產出 `docs/reports/gap/o01-gap-analysis.md`

### Out of Scope

* 任何程式碼修改（包含 refactor、rename、添加 import）
* 設計檔案（`docs/design/`）的任何修改
* 後端或 API 相關分析

---

## 3. Must / Must Not

### Must

* 讀取 `frontend/src/` 的完整目錄結構與所有 CSS/style 相關檔案
* 記錄現有 CSS 架構選型（若存在）
* 以設計契約（`docs/design/components.html` 的 `:root` token 列表）為對照基準
* 在 gap report 中明確記錄 CSS 架構選型決策，供 t02 使用
* 記錄 DM Sans 的當前載入方式（是否已有 woff2 bundle）

### Must Not

* 修改任何 `frontend/src/` 或 `docs/design/` 檔案
* 產出任何 source code
* 推斷尚未確認的架構決策為「已決定」

---

## 4. Inputs

| Artifact                                           | Source                                                    |
| -------------------------------------------------- | --------------------------------------------------------- |
| `frontend/src/` 目錄（完整 CSS/style/config 檔案） | `src/frontend/src/`                                       |
| Light token 參考值                                 | `docs/design/components.html`（`:root` 定義）             |
| Dark token 參考值                                  | `docs/design/dark/_dark.css`（Nocturne DS `:root`）       |
| 目前 CSS 模組設定                                  | `src/frontend/vite.config.*`、`src/frontend/package.json` |

---

## 5. Outputs

| Artifact                | Path                                               |
| ----------------------- | -------------------------------------------------- |
| Gap Analysis Report     | `docs/reports/gap/o01-gap-analysis.md`             |
| Execution Task Boundary | `docs/workflow/boundaries/o01-t01-gap-analysis.md` |
| Evidence                | `docs/workflow/evidence/o01-t01-gap-analysis.md`   |

---

## 6. Acceptance Criteria

* [x] `docs/reports/gap/o01-gap-analysis.md` 存在，包含：
  * 現有 CSS 架構說明（CSS Modules / global / Tailwind / 混用）
  * 現有 token 使用情況（有/無 CSS Custom Properties，若有列出現有 token）
  * 硬編碼色彩數量估計（hex/rgb 出現次數）
  * 物理方向屬性出現情況（padding-left/right 等）
  * DM Sans 字型當前載入方式
  * 現有 ThemeManager / LocaleManager 模組狀態（有/無/名稱）
  * **CSS 架構選型決策**：明確說明 t02 應採用哪種 CSS 架構（含理由）
  * **initTheme 位置決策建議**：index.html inline script 或 Vite entry top-level（含理由）

---

## 7. Test Plan

```
# 無 executable test；結果驗收為 gap report 的完整性

1. 確認 docs/reports/gap/o01-gap-analysis.md 存在
2. 確認報告包含 §6 Acceptance Criteria 中列出的所有項目
3. 確認 CSS 架構選型決策已明確記錄
4. 確認 initTheme 位置建議已記錄
```

---

## 8. Notes

- 此任務是 t02～t09 的必要前置；CSS 架構選型若未決定，t02 無法開始。
- 若 `frontend/src/` 已存在部分 token 系統，需評估是否與 `docs/design/components.html` 的 `:root` 定義一致。
- DM Sans 若已以 CDN 方式載入（非 same-origin bundle），t02/t04 需將其遷移為 Vite bundle（CAS-FE-CON-005）。
