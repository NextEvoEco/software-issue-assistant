---
meta:
  type: objective
  id: "o01-frontend-style-conformance"
  title: "Frontend Style Conformance — 前端樣式對齊設計契約"
  track: "requirement"
  status: "confirmed"
  author: human user
  generate: AI Model
  owner_role: "product-manager"
  source: "i01-frontend-style-conformance + i05 interview"
  created: "2026-09-09"
  updated: "2026-09-09"
refs:
  goal: "docs/formulation/goals/g01-frontend-style-conformance.md"
  intent: "docs/formulation/intents/i01-frontend-style-conformance.md"
  interview: "docs/workflow/interviews/i05-i01-frontend-style-conformance.md"
  primary: "docs/design/App.html"
  related:
    - "docs/design/dark/_dark.css"
    - "docs/design/components.html"
    - "docs/design/personal_settings.html"
    - "docs/design/ar/login.html"
    - "docs/design/dark/personal_settings.html"
    - "docs/workflow/interviews/i06-o01-frontend-style-conformance.md"
relations:
  supersedes: []
  superseded_by: null
---

# Objective: Frontend Style Conformance — 前端樣式對齊設計契約

---

## 1. Goal

React SPA 前端（`frontend/src/`）的視覺呈現、元件樣式、互動狀態與版面結構，在完成本 Objective 後須完整符合 `docs/design/` HTML 設計契約，涵蓋：

- **Light theme**：16 個畫面，以 `docs/design/*.html` 各頁面 inline `<style>` 定義為準
- **Dark theme**：同 16 個畫面，以 `docs/design/dark/_dark.css`（Nocturne DS）token 為準
- **9 個語系**（en / zh-tw / zh-cn / ja / ko / ar / es / fr / ru），含 `ar` 完整 RTL 雙向 Layout

**為何現在做：** `docs/design/` 的 HTML 設計規格已完整建立（144 個畫面檔案），但前端實作係在設計契約完成前進行，兩者存在視覺落差。本 Objective 填補此落差，使設計契約成為前端樣式的單一真實來源，確保後續所有 UI 變更都可追溯至設計規格。

---

## 2. Background

- **設計契約建立過程：** `docs/design/*.html`（Light）於專案初期建立；`docs/design/dark/`（Dark，Nocturne DS）與 9 個語系版本於 2026-09-09 完整建立（commits `4ba0126`、`c705fb1`）。Personal Settings 的 theme toggle 連結已串接設計頁面。
- **現行前端狀態：** React SPA（`frontend/src/`）在設計契約完整之前即已實作，未以 `docs/design/` 作為對齊基準，樣式落差規模待 gap analysis 確認。
- **上游確認鏈：**
  - `g01-frontend-style-conformance`（confirmed）— 確立設計契約對齊目標
  - `i01-frontend-style-conformance`（confirmed）— 確認請求為「前端向設計對齊」
  - `i05` interview（clarified）— 確認 light + dark 同一 Objective、完整 RTL、單一 o01

---

## 3. Scope

### In Scope

**3.1 Design Token 系統**
- 定義 CSS 自定義屬性 token：`--color-*`、`--space-*`（0.7× density）、`--radius-*`、`--font-sans`、`--focus-ring`
- Light token 值：對齊 `docs/design/components.html` inline `<style>` 中的 `:root` 定義
- Dark token 值：對齊 `docs/design/dark/_dark.css` 中的 `:root` 定義（Nocturne DS）
- 禁止在元件 CSS 中硬編碼 hex 色值；所有顏色引用均透過 `var(--color-*)` 取得

**3.2 Light Theme — 16 個畫面**

| 畫面 | 設計規格路徑 |
|---|---|
| Design Index | `docs/design/App.html` |
| Login | `docs/design/login.html` |
| Logout Confirmation | `docs/design/logout_confirmation.html` |
| Account Locked | `docs/design/account_locked.html` |
| Forbidden | `docs/design/forbidden.html` |
| Issue Trace Chat | `docs/design/issue_trace_chat.html` |
| File List | `docs/design/file_list.html` |
| File Upload | `docs/design/file_upload.html` |
| Chat History | `docs/design/chat_history.html` |
| Feedback History | `docs/design/feedback_history.html` |
| User Management | `docs/design/user_management.html` |
| Audit Log | `docs/design/audit_log.html` |
| SMTP Settings | `docs/design/smtp_settings.html` |
| LLM Settings | `docs/design/llm_settings.html` |
| Personal Settings | `docs/design/personal_settings.html` |
| UI Components | `docs/design/components.html` |

**3.3 Dark Theme（Nocturne DS）— 同 16 個畫面**
- Token 來源：`docs/design/dark/_dark.css`（`--color-bg: #161826`、`--color-primary: #9184d9` 等）
- 實作方式：`:root[data-theme="dark"]` 覆寫 light token；`prefers-color-scheme: dark` 作為 system 選項

**3.4 主題切換機制**
- Personal Settings → Theme segmented control（Light / Dark / System）
- Light → Dark 及 Dark → Light 切換在所有 16 個畫面均正確反映
- System 選項跟隨 `prefers-color-scheme`

**3.5 多語系樣式**
- 9 個語系（en / zh-tw / zh-cn / ja / ko / ar / es / fr / ru）的 light + dark 各畫面樣式正確
- 語系對應設計規格：`docs/design/{locale}/` 與 `docs/design/dark/{locale}/`

**3.6 RTL 完整雙向 Layout（ar 語系）**
- `<html dir="rtl">` 由前端依語系設定
- 所有水平間距、邊框、邊距使用邏輯屬性（`padding-inline-*`、`margin-inline-*`、`border-inline-*`）
- 側邊欄、表格欄位、icon 方向等 layout 符合 `docs/design/ar/` 各頁面視覺呈現
- 禁止使用 `padding-left/right`、`margin-left/right`、`border-left/right` 硬編碼（RTL 無法自動鏡像）

**3.7 元件狀態**
- hover、active（pressed）、`:focus-visible`、disabled
- loading 狀態：skeleton 與 spinner（以 `docs/design/components.html` 定義為準）
- callout 狀態：error、success、warning
- 表單驗證狀態（input error border、error message）

**3.8 響應式版面**
- 斷點：1040px / 820px / 720px / 520px，行為符合 `docs/design/` 各頁面的 `@media` 規則
- body 不出現水平捲軸；wide 內容（表格、程式碼區塊）在自身容器內水平捲動

**3.9 字型**
- 主字型：DM Sans（拉丁 / 西里爾）
- CJK 補足：Noto Sans TC（zh-tw）、Noto Sans SC（zh-cn）、Noto Sans JP（ja）、Noto Sans KR（ko）
- 阿拉伯文補足：系統字型 fallback
- 字型載入方式（CDN vs bundle）於 task 階段確認

### Out of Scope

- 後端 API 契約、資料 schema、業務邏輯
- 前端路由架構或狀態管理（除非樣式直接依賴）
- 新功能（不在現有 16 個設計畫面範圍內的功能）
- 第三方 UI library 選型（Bootstrap、MUI、Tailwind UI 等）
- 動態資料整合或 API mock
- `docs/design/` 設計檔案的任何修改
- 效能最佳化（Lighthouse score、bundle size）、SEO、PWA
- Visual regression CI pipeline 建置（屬 STS 範疇，可選）

---

## 4. Constraints

| 類型 | 約束 |
|---|---|
| 設計契約 | `docs/design/*.html` 為唯讀；有衝突時以設計為準，前端需調整 |
| Token 命名 | 語意命名（`--color-bg`、`--color-surface`、`--color-primary` 等）；不引用 Nocturne 內部代號 |
| 色值 | 所有色值透過 `var(--color-*)` 引用；不在元件 CSS 中寫 hex 值 |
| RTL | 邏輯屬性（`*-inline-*`、`*-block-*`）；不使用 `left/right` 硬編碼 |
| 焦點環 | `outline: 2px solid var(--color-primary); outline-offset: 2px` on `:focus-visible`；不留瀏覽器預設藍框 |
| 間距 | 0.7× density scale（`--space-1: 4px` ～ `--space-8: 32px`） |
| 圓角 | `--radius-sm: 6px`、`--radius-md: 8px`、`--radius-lg: 12px` |
| 框架 | React SPA（`frontend/src/`）；不限制 CSS 組織方式（CSS Modules / global / 混用） |
| 字型大小 | 基準 `font-size: 14px`（符合設計頁面 `html { font-size: 14px }`） |

---

## 5. Success Criteria

以下條件全部成立時，本 Objective 可進入驗收：

**5.1 Token 系統**
- [ ] Light 與 Dark token 以 CSS 自定義屬性定義，值與設計規格一致
- [ ] `data-theme="dark"` 切換後，所有使用 `var(--color-*)` 的元素正確呈現 Dark token
- [ ] `prefers-color-scheme: dark` 在 system 選項下自動套用 Dark token
- [ ] 前端 CSS 中無硬編碼 hex 色值（可用 `grep` 驗證）

**5.2 Light Theme 視覺符合**
- [ ] 16 個畫面在 1280px viewport（桌面）的視覺呈現與 `docs/design/*.html` 一致（色彩、字型、間距、元件外觀）
- [ ] 4 個響應式斷點（1040 / 820 / 720 / 520px）的 layout 符合設計 `@media` 規則

**5.3 Dark Theme 視覺符合**
- [ ] 同 16 個畫面在 Dark theme 下與 `docs/design/dark/` 對應頁面一致
- [ ] 主題切換（Light ↔ Dark ↔ System）在所有畫面即時生效，無閃白（FOIT）

**5.4 多語系與 RTL**
- [ ] 8 個非英文語系（zh-tw / zh-cn / ja / ko / ar / es / fr / ru）的 light + dark 各畫面文字正確顯示對應字型
- [ ] `ar` 語系 16 個畫面在 light + dark 兩主題下，RTL layout 符合 `docs/design/ar/` 各頁面（側邊欄鏡像、表格欄位順序、icon 方向等）
- [ ] `ar` 語系前端 CSS 無 `left/right` 硬編碼（可用 `grep` 驗證）

**5.5 元件狀態**
- [ ] 所有互動元素的 `:focus-visible` 焦點環使用 `var(--color-primary)`，符合設計規格
- [ ] hover、active、disabled 狀態視覺符合 `docs/design/components.html`
- [ ] skeleton、spinner、error callout、success callout、warning callout 符合設計規格

**5.6 主題切換入口**
- [ ] Personal Settings 的 Theme segmented control 在 Light / Dark / System 三個選項間切換正確
- [ ] 主題設定在頁面重整後保持（localStorage 或等效機制）

---

## 6. Open Questions

以下問題不阻擋 Objective 確認或規格生成，但應在相應 task 開始前解決：

| # | 問題 | 負責方 | 狀態 | 處理層級 |
|---|---|---|---|---|
| 1 | Gap 規模：現行前端與設計的樣式差異範圍（需 `frontend/src/` gap analysis） | AI | open | task 開始前 |
| 2 | 現有 CSS 架構：CSS Modules / global stylesheet / Tailwind / 混用？影響 token 導入策略 | AI | open | t01 token foundation |
| 3 | 字型載入：DM Sans 本機 bundle；Noto Sans 系列 Google Fonts CDN；系統字型 fallback（阿拉伯、Cyrillic） | human | resolved（i06） | — |
| 4 | 主題切換機制：localStorage（key: `theme`，值: `"light" \| "dark" \| "system"`）；讀取失敗預設 `"system"` | human | resolved（i06） | — |
| 5 | Visual regression testing：是否引入 Playwright 截圖比對？ | human | open | STS 規格時確認 |

---

## 7. Confirmation

**Confirmed by:** user（via /adc-review objective o01）
**Confirmed at:** 2026-09-09
**Signature:** Approved by review — 無 blocker，進入規格生成階段。
