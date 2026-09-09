---
meta:
  type: goal
  id: "g01-frontend-style-conformance"
  title: "Frontend Style Conformance — 前端樣式對齊 docs/design/"
  track: "requirement"
  status: "confirmed"
  author: human user
  generate: AI Model
  owner_role: "project-manager"
  source: "design files inspection + implementation gap analysis"
  created: "2026-09-09"
  updated: "2026-09-09"
refs:
  intent: "docs/formulation/intents/i01-frontend-style-conformance.md"
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  primary: "docs/design/App.html"
  related:
    - "docs/design/dark/App.html"
    - "docs/design/login.html"
    - "docs/design/logout_confirmation.html"
    - "docs/design/account_locked.html"
    - "docs/design/forbidden.html"
    - "docs/design/user_management.html"
    - "docs/design/audit_log.html"
    - "docs/design/smtp_settings.html"
    - "docs/design/llm_settings.html"
    - "docs/design/personal_settings.html"
    - "docs/design/file_upload.html"
    - "docs/design/file_list.html"
    - "docs/design/chat_history.html"
    - "docs/design/feedback_history.html"
    - "docs/design/components.html"
    - "docs/design/ui-components.md"
    - "docs/design/dark/_dark.css"
    - "docs/formulation/goals/g00-product-goals-roadmap.md"
relations:
  supersedes: []
  superseded_by: null
---

# Goal: Frontend Style Conformance — 前端樣式對齊 docs/design/

---

## 1. Purpose

調整現行 React SPA 前端的樣式，使其視覺呈現、元件結構與互動狀態符合 `docs/design/*.html` 所定義的設計規格。

`docs/design/` 是本專案的 UI 設計契約來源：每個 HTML 頁面定義了版面、色彩 token、字型、間距、元件狀態與響應式行為。現行前端實作與這些規格存在落差，本 goal 的目的是確立「以設計檔案為準」的對齊方向，讓後續 intent、objective 與 task 能夠有明確的設計契約依據。

---

## 2. Scope

### Covers

* **Light theme**：`docs/design/*.html` 定義的所有頁面 — 16 個畫面，包含 App shell、auth 流程、資料管理、設定與 admin 功能。
* **Dark theme**：`docs/design/dark/` Nocturne 暗色主題，對應相同 16 個畫面。
* **多語系**：9 個語系（`en` / `zh-tw` / `zh-cn` / `ja` / `ko` / `ar` / `es` / `fr` / `ru`），含 RTL（`ar`）。
* **Design token 對齊**：色彩（light / dark）、字型（DM Sans + Noto Sans CJK/Arab/Cyrillic）、間距（0.7× density）、圓角、陰影、焦點環。
* **元件結構**：Shell / side-nav、workspace / topline / hero、card / panel、table、form、button variants、tag variants、segmented control、callout、progress、dialog、dropzone、skeleton、spinner、timeline、lang-grid。
* **互動與狀態**：hover、active（pressed）、`:focus-visible`、disabled、loading（skeleton / spinner）、error / success / warning callout。
* **響應式**：斷點 1040 / 820 / 720 / 520px，mobile-first layout。
* **主題切換**：Personal Settings 的 Light / Dark toggle（已連結至對應頁面），前端對應 CSS 變數切換機制。
* **Auth 狀態畫面**：Login、Logout Confirmation、Account Locked、Forbidden。

### Does Not Cover

* 後端 API 契約、資料 schema 或業務邏輯。
* 前端路由架構或狀態管理（除非樣式依賴其結果）。
* 新功能需求；本 goal 僅針對現有 16 個畫面的樣式對齊。
* 動態資料 mock / API 整合（設計頁面使用靜態資料，對齊目標以視覺層為主）。
* 第三方 UI library 選型；前端可用任意方式達成視覺一致性。
* 效能最佳化、SEO 或 PWA 需求。

---

## 3. Confirmed Decisions

* **設計檔案為準則**：`docs/design/` HTML 頁面是 UI 設計契約的唯一來源；有衝突時以設計檔案為主，前端程式碼須調整。
* **Light / Dark 雙主題**：前端需支援 light（預設）與 dark 兩套 token；dark theme 以 Nocturne DS（`docs/design/dark/_dark.css`）為準。
* **系統主題（System）**：`system` 選項跟隨 `prefers-color-scheme`，無需額外設計頁面。
* **字型方向**：DM Sans 作為主要西文字型；CJK 補足 Noto Sans TC / SC / JP / KR；阿拉伯文補足系統字型。
* **Color token 命名**：前端實作以語意命名（`--color-bg`、`--color-surface`、`--color-primary` 等），與 `_dark.css` token 一致，不硬編碼 hex 值。
* **RTL 支援**：`ar` 語系頁面需套用 `dir="rtl"`；layout 以 `border-inline-*`、`padding-inline-*` 等邏輯屬性實作，不使用 `border-left/right` 硬編碼。
* **焦點環**：所有互動元素統一使用 `outline: 2px solid var(--color-primary); outline-offset: 2px`（`:focus-visible`），不留瀏覽器預設藍框。
* **設計 token 範圍**：間距沿用 0.7× density scale（`--space-1` ～ `--space-8`）；圓角 `--radius-sm/md/lg`；陰影由 token 提供，不自定義 `box-shadow`。

---

## 4. Design File Inventory

| 畫面 | Light 路徑 | Dark 路徑 | 類型 |
|------|-----------|-----------|------|
| Design Index | `docs/design/App.html` | `docs/design/dark/App.html` | Index |
| Login | `docs/design/login.html` | `docs/design/dark/login.html` | Auth |
| Logout Confirmation | `docs/design/logout_confirmation.html` | `docs/design/dark/logout_confirmation.html` | Auth |
| Account Locked | `docs/design/account_locked.html` | `docs/design/dark/account_locked.html` | Auth |
| Forbidden | `docs/design/forbidden.html` | `docs/design/dark/forbidden.html` | Auth |
| Issue Trace Chat | `docs/design/issue_trace_chat.html` | `docs/design/dark/issue_trace_chat.html` | App |
| File List | `docs/design/file_list.html` | `docs/design/dark/file_list.html` | App |
| File Upload | `docs/design/file_upload.html` | `docs/design/dark/file_upload.html` | App |
| Chat History | `docs/design/chat_history.html` | `docs/design/dark/chat_history.html` | App |
| Feedback History | `docs/design/feedback_history.html` | `docs/design/dark/feedback_history.html` | App |
| User Management | `docs/design/user_management.html` | `docs/design/dark/user_management.html` | Admin |
| Audit Log | `docs/design/audit_log.html` | `docs/design/dark/audit_log.html` | Admin |
| SMTP Settings | `docs/design/smtp_settings.html` | `docs/design/dark/smtp_settings.html` | Admin |
| LLM Settings | `docs/design/llm_settings.html` | `docs/design/dark/llm_settings.html` | Admin |
| Personal Settings | `docs/design/personal_settings.html` | `docs/design/dark/personal_settings.html` | User |
| UI Components | `docs/design/components.html` | `docs/design/dark/components.html` | Reference |

多語系版本：以上各畫面在 `docs/design/{ar,es,fr,ja,ko,ru,zh-cn,zh-tw}/` 與 `docs/design/dark/{locale}/` 各有一份。

---

## 5. Token Reference

### 5.1 Light Theme Tokens

| Token 名稱 | 值 | 用途 |
|---|---|---|
| `--color-bg` | `#f4f1ec` | 頁面底色 |
| `--color-nav` | `#eeebe3` | 側邊欄底色 |
| `--color-surface` | `#fffefa` | workspace / card 底色 |
| `--color-card` | `#fff` | card / panel 底色 |
| `--color-border` | `#e2dbd1` | 通用邊框 |
| `--color-border-strong` | `#dbd4c8` | 強調邊框 |
| `--color-text` | `#111827` | 主文字 |
| `--color-heading` | `#0f172a` | 標題文字 |
| `--color-muted` | `#5f5b55` | 次要文字 |
| `--color-muted-2` | `#a09a91` | 更淡文字 |
| `--color-primary` | `#4a6fa5` | 主色 / accent |
| `--color-primary-strong` | `#315f9f` | 深一階主色 |
| `--color-primary-soft` | `#eaf2ff` | 淺藍背景 (tag-blue) |
| `--color-success` | `#15803d` | 成功狀態 |
| `--color-success-soft` | `#ecfdf3` | 成功淡背景 |
| `--color-danger` | `#b91c1c` | 錯誤 / 危險狀態 |
| `--color-danger-soft` | `#fff1f1` | 錯誤淡背景 |
| `--color-warning` | `#92400e` | 警告狀態 |
| `--color-warning-soft` | `#fdf9ee` | 警告淡背景 |

### 5.2 Dark Theme Tokens（Nocturne）

| Token 名稱 | 值 | 用途 |
|---|---|---|
| `--color-bg` | `#161826` | 頁面底色 |
| `--color-nav` | `#1d2035` | 側邊欄底色 |
| `--color-surface` | `#232532` | workspace / card 底色 |
| `--color-card` | `#232532` | card / panel 底色 |
| `--color-border` | `#3f424d` | 通用邊框 |
| `--color-text` | `#e9e9ed` | 主文字 |
| `--color-heading` | `#f3f5fe` | 標題文字 |
| `--color-muted` | `#9397ab` | 次要文字 |
| `--color-primary` | `#9184d9` | 主色 / accent（blurple） |
| `--color-primary-strong` | `#b5abfc` | 可讀 accent（深底用） |
| `--color-primary-soft` | `#2b2741` | accent 淡背景 |
| `--color-success` | `#4ade80` | 成功狀態 |
| `--color-danger` | `#f87171` | 錯誤狀態 |
| `--color-warning` | `#fbbf24` | 警告狀態 |

完整 token 清單見 `docs/design/dark/_dark.css`（`:root` 區塊）。

### 5.3 共用 Token（與主題無關）

| Token | 值 |
|---|---|
| `--font-sans` | `"DM Sans", "Noto Sans TC", "Noto Sans SC", "Noto Sans JP", "Noto Sans KR", system-ui, sans-serif` |
| `--space-1 ~ --space-8` | `4px / 8px / 12px / 16px / 20px / 24px / 32px`（0.7× density） |
| `--radius-sm / md / lg` | `6px / 8px / 12px` |
| `--focus-ring` | `0 0 0 3px rgba(accent, .30)` |

---

## 6. Artifact Chain

| Stage | Artifact | Path / Status |
|---|---|---|
| Goal | 本文件 | `docs/formulation/goals/g01-frontend-style-conformance.md` |
| Intent | 待建立 | `docs/formulation/intents/i01-frontend-style-conformance.md` |
| Objective | 待建立 | `docs/formulation/objectives/o01-frontend-style-conformance.md` |
| Task Plan | 待建立 | `docs/workflow/tasks/o01/plan.md` |
| Tasks | 待建立 | `docs/workflow/tasks/o01/t01-…` |
| Design Source | 已存在 | `docs/design/*.html`（light）、`docs/design/dark/`（dark） |
| Implementation | 待對齊 | `frontend/src/` |

---

## 7. Success Condition

本 goal 在以下條件都成立時可交接給下游 intent 與 objective：

- [ ] 16 個畫面的設計規格（light + dark）已建立清單，且每個畫面均能從 `docs/design/` 找到對應的 HTML 設計檔案。
- [ ] Light / Dark token 對照表已確認，前端實作方式（CSS 自定義屬性）已定義。
- [ ] RTL（`ar` 語系）對齊方式已確認：使用邏輯屬性，`dir` 屬性由前端依語系設定。
- [ ] 主題切換入口（Personal Settings → Theme → Dark / Light）已連結至 `docs/design/dark/` 對應頁面。
- [ ] 字型載入方式（Google Fonts 或本機 bundle）已確認。
- [ ] 焦點環、disabled 樣式、loading 狀態（skeleton / spinner）的視覺規格已與 `docs/design/components.html` 對齊。
- [ ] Scope 邊界已明確：本 goal 僅涵蓋樣式對齊，不包含後端整合或新功能需求。

---

## 8. Notes

### 8.1 設計契約來源

* **Light theme**：`docs/design/*.html` 各頁面的 inline `<style>` 為規格來源；CSS 自定義屬性（`--color-*`、`--space-*`、`--radius-*`）為 token 基準。
* **Dark theme**：`docs/design/dark/_dark.css` 為單一 token 來源；各頁面僅引用此 CSS，HTML body 與 light 版本相同。
* **多語系**：各語系設計頁面位於 `docs/design/{locale}/` 和 `docs/design/dark/{locale}/`；文字已本地化，CSS 結構與英文版相同。

### 8.2 主題切換連結

`personal_settings.html` 的 Theme segmented control 已連結：
* Light 版「Dark」按鈕 → `dark/{locale}/personal_settings.html`
* Dark 版「Light」按鈕 → `../../{locale}/personal_settings.html`
* 前端實作時需對應此機制，以 CSS class / `data-theme` attribute 控制主題切換。

### 8.3 與 g00 的關係

本 goal（g01）聚焦於 **UI 樣式對齊**，是 g00 「UI 設計契約」原則的實作化延伸：
* g00 確立「以 `docs/design/` 為設計契約」的方向。
* g01 確立「如何對齊現行前端樣式」的具體 goal，以設計檔案為準則驅動 intent、objective 與 task。
