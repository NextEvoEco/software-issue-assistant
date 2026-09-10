---
meta:
  type: task
  id: "o01-t08-ar-rtl-conformance"
  title: "ar RTL 16 畫面視覺合規 — light + dark"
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
    - "docs/specs/cis.md"
    - "docs/specs/sts.md"
  execution_boundary: "docs/workflow/boundaries/o01-t08-ar-rtl-conformance.md"
  evidence: "docs/workflow/evidence/o01-t08-ar-rtl-conformance.md"
  primary: "docs/design/ar/login.html"
  related:
    - "docs/design/ar/"
    - "docs/design/dark/ar/"
    - "docs/workflow/tasks/o01/t04-locale-font-loader.md"
    - "docs/workflow/tasks/o01/t06-light-theme-conformance.md"
    - "docs/workflow/tasks/o01/t07-dark-theme-conformance.md"
relations:
  depends_on:
    - "docs/workflow/tasks/o01/t04-locale-font-loader.md"
    - "docs/workflow/tasks/o01/t06-light-theme-conformance.md"
    - "docs/workflow/tasks/o01/t07-dark-theme-conformance.md"
  supersedes: []
  superseded_by: null
---

# Task: ar RTL 16 畫面視覺合規 — light + dark

> This is an Implementation Task. Its Execution Task Boundary is at
> `docs/workflow/boundaries/o01-t08-ar-rtl-conformance.md`.

---

## 1. Purpose

確保切換至 `ar` 語系後，`<html dir="rtl">` 由 LocaleManager（t04）正確設定，16 個畫面在 light + dark 兩主題下版面配置與 `docs/design/ar/` 和 `docs/design/dark/ar/` 對應設計頁面一致（側邊欄鏡像、表格欄位順序、icon 方向、導覽結構）。RTL 行為完全依賴 t06/t07 已套用的 CSS 邏輯屬性（`padding-inline-*` 等）自動生效，無需額外 RTL CSS override。切換回非 ar 語系後 `dir` 恢復 `"ltr"`。

---

## 2. Boundary

### In Scope

* 確認 t04 LocaleManager 對 ar 語系正確設定 `dir="rtl"`
* 確認所有元件 CSS 使用 CSS 邏輯屬性（t06/t07 已建立，本任務驗證並修正遺漏）
* ar 語系 16 個畫面在 light theme 下對照 `docs/design/ar/*.html` 目視驗證
* ar 語系 16 個畫面在 dark theme 下對照 `docs/design/dark/ar/*.html` 目視驗證
* 修正任何元件中殘留的物理方向屬性（`padding-left/right` 等）
* 切換回 en 後確認 `dir="ltr"` 恢復

### Out of Scope

* ar 語系阿拉伯文字型 — 屬 t09（系統字型 fallback）
* RTL 設計頁面的任何修改（`docs/design/ar/` 唯讀）
* 非 ar 語系的 RTL 測試（只有 ar 使用 RTL）

---

## 3. Must / Must Not

### Must

* ar 語系 → `document.documentElement.getAttribute("dir") === "rtl"`（CAS-FE-CON-002）
* RTL layout 由 `dir="rtl"` + CSS 邏輯屬性自動產生，無額外 RTL CSS override 規則
* `npm run lint:rtl` 零 match（所有物理方向屬性已移除）
* ar 語系 16 個畫面 light + dark 版面與 `docs/design/ar/` 和 `docs/design/dark/ar/` 一致
* 切換回非 ar 語系後 `dir="ltr"` 恢復

### Must Not

* 為 ar 語系新增 `[dir="rtl"]` CSS 覆寫規則（依賴邏輯屬性，不引入 RTL-specific CSS）
* 修改 `docs/design/ar/` 設計檔案
* 使用 `padding-left/right`、`margin-left/right`、`border-left/right`（CON-LOGIC-001）

---

## 4. Inputs

| Artifact                       | Source                                            |
| ------------------------------ | ------------------------------------------------- |
| LocaleManager（t04 輸出）      | `src/frontend/src/shared/locale/LocaleManager.ts` |
| Light 合規元件 CSS（t06 輸出） | `src/frontend/src/` 各元件目錄                    |
| Dark 合規元件 CSS（t07 輸出）  | `src/frontend/src/` 各元件目錄                    |
| ar 語系 light 設計頁面         | `docs/design/ar/*.html`（唯讀）                   |
| ar 語系 dark 設計頁面          | `docs/design/dark/ar/*.html`（唯讀）              |

---

## 5. Outputs

| Artifact                               | Path                                                     |
| -------------------------------------- | -------------------------------------------------------- |
| 修正的元件 CSS（移除物理方向屬性殘留） | `src/frontend/src/` 各元件目錄                           |
| Execution Task Boundary                | `docs/workflow/boundaries/o01-t08-ar-rtl-conformance.md` |
| Evidence                               | `docs/workflow/evidence/o01-t08-ar-rtl-conformance.md`   |

---

## 6. Acceptance Criteria

* [x] ar 語系：`document.documentElement.getAttribute("dir") === "rtl"` 可觀察（STS-TC-E2E-012）
* [x] ar 語系 16 個畫面 light theme：側邊欄、topline、workspace 等水平位置與 `docs/design/ar/` 一致（鏡像）（STS-TC-E2E-012）
* [x] ar 語系 16 個畫面 dark theme：與 `docs/design/dark/ar/` 一致（STS-TC-E2E-012）
* [x] 表格欄位順序、返回箭頭方向等 RTL 視覺細節正確（STS-TC-E2E-012）
* [x] 切換回 en 後 `dir === "ltr"` 可觀察（STS-TC-E2E-012）
* [x] `npm run lint:rtl` 零 match（STS-TC-INT-015）
* [x] `npm run lint:colors` 零 match（STS-TC-INT-014）

---

## 7. Test Plan

```bash
# PR-blocking grep
npm run lint:colors && npm run lint:rtl

# RTL 視覺合規手動驗證：
# 1. 切換語系至 ar
# 2. 確認 document.documentElement.getAttribute("dir") === "rtl"
# 3. 逐一瀏覽 16 個畫面（light theme），對照 docs/design/ar/*.html
#    - 側邊欄在右側
#    - 導覽返回箭頭方向正確
#    - 表格欄位順序正確
# 4. 切換至 dark theme，對照 docs/design/dark/ar/*.html 重複驗證
# 5. 切換回 en → 確認 dir="ltr" 恢復，layout 正常
```

---

## 8. Notes

- 若 t06/t07 已正確使用 CSS 邏輯屬性，本任務的主要工作是目視驗證而非修改。
- 若發現元件有 `padding-left/right` 殘留，需遷移至 `padding-inline-start/end`；此工作量取決於 t01 gap analysis 的結果。
- 阿拉伯文字元的字型顯示（系統 fallback）屬 t09；本任務僅驗證 layout 方向，不驗證字型。
- `docs/design/ar/` 下若缺少某個畫面的 ar 版本，該畫面的 RTL 測試以 `dir="rtl"` 下的 light 設計原版鏡像效果為基準。
