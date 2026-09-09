---
meta:
  type: intent
  id: "i01-frontend-style-conformance"
  title: "Frontend Style Conformance — 前端樣式與設計檔案對齊"
  track: "requirement"
  status: "confirmed"
  author: human user
  generate: AI Model
  owner_role: "product-manager"
  source: "user request + g01 goal"
  created: "2026-09-09"
  updated: "2026-09-09"
refs:
  goal: "docs/formulation/goals/g01-frontend-style-conformance.md"
  interview: "docs/workflow/interviews/i05-i01-frontend-style-conformance.md"
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  design:
    - "docs/design/App.html"
    - "docs/design/components.html"
    - "docs/design/personal_settings.html"
    - "docs/design/dark/_dark.css"
  tech: []
relations:
  supersedes: []
  superseded_by: null
---

# Intent: Frontend Style Conformance — 前端樣式與設計檔案對齊

---

## 1. Original Request

使用者請求：「調整現行前端樣式以符合 `docs/design/*.html` 的樣式」。

`docs/design/` 目錄已存在完整的 HTML 設計規格（16 個畫面、light + dark 雙主題、9 個語系），但現行 React SPA 前端的樣式與設計檔案之間存在落差。本 intent 要求識別並消除這個落差，使前端視覺呈現符合設計契約。

---

## 2. Motivation

`docs/design/*.html` 是本專案的 UI 設計契約：每個頁面定義了色彩 token、字型、間距、元件結構、互動狀態與響應式行為。在設計檔案完整建立之前，前端以先實作再補設計的方式進行，導致目前實作與設計契約之間存在樣式落差。

若不對齊：

- 各功能頁面的視覺一致性無法保證
- Dark theme 與 RTL 語系無法有效覆蓋
- 設計規格的價值無法落實於產品

對齊完成後，`docs/design/*.html` 將成為前端樣式的單一真實來源，所有未來的 UI 變更都可以追溯至設計契約。

---

## 3. Known Constraints

### 設計契約來源

- **Light theme（16 個畫面）**：`docs/design/*.html` — 各頁面 inline `<style>` 定義色彩、字型、間距、元件樣式。
- **Dark theme（同 16 個畫面）**：`docs/design/dark/` — 單一 `_dark.css`（Nocturne DS）覆蓋所有 token。
- **多語系**：`docs/design/{ar,es,fr,ja,ko,ru,zh-cn,zh-tw}/` 與 `docs/design/dark/{locale}/` — 文字已本地化，CSS 結構與英文版相同。
- 設計檔案是 **唯讀的規格契約**；本 intent 的工作是對齊前端，不是修改設計檔案。

### 技術範圍

- 前端框架：React SPA（`frontend/src/`）
- 樣式機制：CSS 自定義屬性（`--color-*`、`--space-*`、`--radius-*`）；不硬編碼 hex 值
- 主題切換：`data-theme` attribute 或 CSS class 控制；跟隨 `prefers-color-scheme` 作為 system 選項
- RTL：`ar` 語系使用 `dir="rtl"` + 邏輯屬性（`padding-inline-*`、`border-inline-*`）
- 字型：DM Sans（主要西文）+ Noto Sans TC / SC / JP / KR + 系統字型（阿拉伯、Cyrillic）

### 設計畫面清單

| 類型 | 畫面（共 16 個） |
|---|---|
| Auth | Login、Logout Confirmation、Account Locked、Forbidden |
| App | Issue Trace Chat、File List、File Upload、Chat History、Feedback History |
| Admin | User Management、Audit Log、SMTP Settings、LLM Settings |
| User | Personal Settings |
| Reference | UI Components (components.html) |
| Index | App (Design Index) |

### 已知邊界

- 本 intent 範圍僅涵蓋 **樣式對齊**（CSS token、元件視覺、響應式、主題、語系）
- 不包含：後端 API 變更、業務邏輯、新功能、第三方 UI library 選型
- 不包含：動態資料整合或 API mock

---

## 4. Unknowns

以下問題在 intent 階段尚未明確，需在 objective 定義或 interview 階段釐清：

1. **Gap 規模**：現行前端與設計檔案之間有多少樣式差異？是否有系統性的舊 token 或 hardcoded 值需要全面替換？
2. **作業方式**：是「一次性重寫 CSS」還是「逐畫面漸進對齊」？若逐畫面，優先序為何？
3. **現有 CSS 架構**：`frontend/src/` 目前的樣式組織方式（CSS Modules、global stylesheet、Tailwind 等）是否影響 token 導入方式？
4. **字型載入**：DM Sans 與 Noto Sans 系列是從 Google Fonts CDN 載入，或本機 bundle？需考量 CSP 與離線情境。
5. **主題切換機制**：`data-theme` attribute 由誰管理（React context、localStorage、URL param）？
6. **測試策略**：視覺對齊以目視 review + 設計截圖比對，或引入 visual regression testing（如 Playwright 截圖比對）？
7. **Dark theme 上線時間**：Dark theme 是與 light 同步完成，或分兩期交付？
8. **RTL 實作深度**：`ar` 語系需要完整 RTL layout，或僅文字方向對齊？

---

## 5. Notes

### 上游 Goal 狀態

`docs/formulation/goals/g01-frontend-style-conformance.md` 目前狀態為 `draft`，review 結果為 `changes_requested`（blocker: `meta.owner_role` 需更正為 `"project-manager"`）。本 intent 依賴 g01 的內容（目標方向、scope、confirmed decisions），但 g01 的 metadata 修正不影響 intent 的實質範圍。建議在 intent 確認前同步修正 g01 並重新 review。

### 優先依設計，而非現行實作

任何現行前端實作與設計檔案有衝突時，**以設計檔案為準**。本 intent 明確採用「前端向設計契約對齊」的方向，而非「更新設計以反映現有實作」。

### Artifact Chain 位置

本 intent 在鏈中的位置：

```
g01-frontend-style-conformance (Goal, draft/changes_requested)
  → i01-frontend-style-conformance (本文件, Intent, draft)
    → o01-frontend-style-conformance (Objective, 待建立)
      → specifications → tasks → implementation → verification
```
