---
meta:
  type: task
  id: "o01-t07-dark-theme-conformance"
  title: "Dark Theme 16 畫面視覺合規 — Nocturne DS"
  track: "requirement"
  status: "completed"
  complexity: "M"
  estimated_duration: "2–3 days"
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
    - "docs/specs/cas.md"
    - "docs/specs/sts.md"
  execution_boundary: "docs/workflow/boundaries/o01-t07-dark-theme-conformance.md"
  evidence: "docs/workflow/evidence/o01-t07-dark-theme-conformance.md"
  primary: "docs/design/dark/_dark.css"
  related:
    - "docs/design/dark/personal_settings.html"
    - "docs/workflow/tasks/o01/t06-light-theme-conformance.md"
relations:
  depends_on:
    - "docs/workflow/tasks/o01/t06-light-theme-conformance.md"
  supersedes: []
  superseded_by: null
---

# Task: Dark Theme 16 畫面視覺合規 — Nocturne DS

> This is an Implementation Task. Its Execution Task Boundary is at
> `docs/workflow/boundaries/o01-t07-dark-theme-conformance.md`.

---

## 1. Purpose

在 t06（light theme 16 畫面）完成後，確保所有 16 個畫面在 `data-theme="dark"` 時，色彩切換至 Nocturne DS token，視覺呈現與 `docs/design/dark/` 對應設計頁面一致。由於 t02 已建立 `:root[data-theme="dark"]` token 覆寫，理論上所有使用 `var(--color-*)` 的元件 CSS 應自動呈現 dark 色彩。本任務驗證無特例（無元件因某種原因未套用 token），修正任何意外的 light 色彩殘留，並確認 light ↔ dark 切換即時生效、無 FOIT。

---

## 2. Boundary

### In Scope

* 16 個畫面在 `data-theme="dark"` 下與 `docs/design/dark/*.html`（若存在）目視一致
* 色彩使用 Nocturne DS token 值（`--color-bg: #161826`、`--color-primary: #9184d9` 等）
* light ↔ dark 切換即時生效（無 JS token 操作，純 CSS attribute 切換）
* 修正任何元件中殘留的硬編碼色彩或 light 專用色彩
* 確認 FOIT 不發生（切換後文字始終可見）

### Out of Scope

* Token 定義本身 — 屬 t02（已確定 dark token 值）
* ThemeManager 邏輯 — 屬 t03
* ar RTL layout — 屬 t08
* 多語字型 — 屬 t09
* `docs/design/` 修改

---

## 3. Must / Must Not

### Must

* 16 個畫面在 dark theme 下使用 Nocturne DS token（`--color-bg: #161826`、`--color-surface`、`--color-primary: #9184d9` 等）
* 元件 CSS 只使用 `var(--color-*)` 引用色彩（繼承 t06 合規性）
* light ↔ dark 切換即時生效（`data-theme` attribute 變更後無需重整）
* 間距、字型、元件結構與 light theme 版本相同（只有色彩 token 替換）
* `npm run lint:colors` 零 match，`npm run lint:rtl` 零 match

### Must Not

* 以 JS 逐一更新元件 style（token 切換純 CSS 驅動）
* 在 dark mode 下出現硬編碼 light 色彩（如 `background: white`、`color: #333`）
* 修改 `docs/design/` 設計檔案

---

## 4. Inputs

| Artifact                        | Source                                                            |
| ------------------------------- | ----------------------------------------------------------------- |
| Dark token 定義（t02 輸出）     | `src/frontend/src/shared/styles/`（`:root[data-theme="dark"]`）   |
| Dark 設計參考                   | `docs/design/dark/_dark.css`、`docs/design/dark/*.html`（若存在） |
| Light theme 16 畫面（t06 輸出） | 各 React 元件 CSS 已合規                                          |

---

## 5. Outputs

| Artifact                              | Path                                                         |
| ------------------------------------- | ------------------------------------------------------------ |
| 修正的元件 CSS（若有殘留 light 色彩） | `src/frontend/src/` 各元件目錄                               |
| Execution Task Boundary               | `docs/workflow/boundaries/o01-t07-dark-theme-conformance.md` |
| Evidence                              | `docs/workflow/evidence/o01-t07-dark-theme-conformance.md`   |

---

## 6. Acceptance Criteria

* [x] 16 個畫面在 `data-theme="dark"` 下，背景色、文字色、邊框色、surface、card 均使用 Nocturne DS token 值（STS-TC-E2E-011）
* [x] 與 `docs/design/dark/` 對應設計頁面目視一致（STS-TC-E2E-011）
* [x] light ↔ dark 切換後色彩即時更新，文字始終可見（無 FOIT）（STS-TC-E2E-011）
* [x] 間距、字型、元件結構與 light theme 版本相同（STS-TC-E2E-011）
* [x] `npm run lint:colors` 零 match，`npm run lint:rtl` 零 match（繼承 t06）

---

## 7. Test Plan

```bash
# PR-blocking grep
npm run lint:colors && npm run lint:rtl

# 視覺合規手動驗證（dark theme）：
# 1. 設定 document.documentElement.setAttribute("data-theme", "dark")
# 2. 逐一瀏覽 16 個畫面，對照 docs/design/dark/ 目視確認 Nocturne DS 色彩
# 3. 切換 data-theme="light" ↔ "dark" 數次，觀察即時切換，無閃爍
# 4. 確認無元件殘留 light 色彩（DevTools → Elements → Computed，查看 background-color 等）
```

---

## 8. Notes

- 若 `docs/design/dark/` 下存在個別畫面的 dark 版本頁面，以該頁面為準；若不存在，以 `_dark.css` token 值套用至 light 設計頁面的元件外觀為目標。
- Dark token 在 t02 中已完整定義；本任務的主要工作是確認沒有元件「漏網」（未使用 token）。
- 若 t06 時已正確使用 `var(--color-*)` 且無硬編碼色彩，本任務的工作量應相對較小（M 複雜度）。
- 切換 FOIT 測試：使用 Performance 面板錄製 data-theme 切換，確認文字在切換過程中始終可見。
