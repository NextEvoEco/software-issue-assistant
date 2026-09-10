---
id: "srs-o01-frontend-style-conformance"
document: "Software Requirements Specification — Frontend Style Conformance"
version: "1.0.0"
status: "confirmed"
requirements_baseline: srs
author: human user
generate: AI Model
owner_role: system-analyst
refs:
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  boundary: "docs/workflow/boundaries/srs-b02-frontend-style-conformance.md"
  interview:
    - "docs/workflow/interviews/i05-i01-frontend-style-conformance.md"
    - "docs/workflow/interviews/i06-o01-frontend-style-conformance.md"
  impact_report: null
  source_sba: null
  source_sfr: null
  source_snfr: null
  transform: null
  upstream:
    - "docs/formulation/goals/g01-frontend-style-conformance.md"
    - "docs/formulation/intents/i01-frontend-style-conformance.md"
    - "docs/formulation/objectives/o01-frontend-style-conformance.md"
  primary: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  related:
    - "docs/design/components.html"
    - "docs/design/dark/_dark.css"
    - "docs/design/personal_settings.html"
    - "docs/design/ar/login.html"
trace_ids:
  - "FR-TOKEN-001"
  - "FR-TOKEN-002"
  - "FR-TOKEN-003"
  - "FR-LIGHT-001"
  - "FR-LIGHT-002"
  - "FR-DARK-001"
  - "FR-DARK-002"
  - "FR-TOGGLE-001"
  - "FR-TOGGLE-002"
  - "FR-TOGGLE-003"
  - "FR-STORE-001"
  - "FR-STORE-002"
  - "FR-RTL-001"
  - "FR-RTL-002"
  - "FR-FONT-001"
  - "FR-FONT-002"
  - "FR-FONT-003"
  - "FR-COMP-001"
  - "FR-COMP-002"
  - "FR-COMP-003"
  - "FR-COMP-004"
  - "FR-LOCALE-001"
  - "NFR-PERF-001"
  - "NFR-CSP-001"
  - "NFR-A11Y-001"
  - "NFR-MAINT-001"
  - "NFR-MAINT-002"
  - "CON-DESIGN-001"
  - "CON-CSS-001"
  - "CON-LOGIC-001"
  - "CON-FRAME-001"
  - "BA-CONTRACT-001"
created: "2026-09-09"
updated: "2026-09-09"
---

# Software Requirements Specification (SRS)

> Generation Boundary: `docs/workflow/boundaries/srs-b02-frontend-style-conformance.md`
> This document must remain within its target Boundary and preserve Objective and upstream refs.

---

## Change History

| Version | Date | Author | Description |
| --- | --- | --- | --- |
| 1.0.0 | 2026-09-09 | AI Model | Initial generation from o01 + i05 + i06 |

---

## 1. Introduction

### 1.1 Purpose

本 SRS 定義 React SPA 前端（`frontend/src/`）對齊 `docs/design/` HTML 設計契約所需的全部功能需求、非功能需求、限制條件與業務規則。所有需求帶有穩定 Trace ID，可追溯至 Objective o01，並供下游 SDS、STS、task 規劃直接引用。

### 1.2 Scope

**涵蓋：**

| 維度 | 範圍 |
| --- | --- |
| 設計畫面 | 16 個（Auth 4、App 5、Admin 4、User 1、Reference 1、Index 1） |
| 主題 | Light（`docs/design/*.html`）+ Dark（`docs/design/dark/`，Nocturne DS） |
| 語系 | en / zh-tw / zh-cn / ja / ko / ar / es / fr / ru（9 個） |
| RTL | ar 語系完整雙向 layout（邏輯屬性） |
| 技術層 | CSS token 系統、主題切換、字型載入、元件狀態、響應式版面 |

**不涵蓋：** 後端 API、業務邏輯、新功能、第三方 UI library 選型、Visual regression CI（STS 另定）。

### 1.3 Definitions, Acronyms, Abbreviations

| Term | Description |
| --- | --- |
| CSS Custom Property | CSS 變數，格式 `--name: value`；透過 `var(--name)` 引用 |
| Design Token | 以 CSS 自定義屬性實現的設計語意值（色彩、間距、圓角等） |
| Light Theme | 以 `docs/design/components.html` inline `<style>` 定義的預設亮色方案 |
| Dark Theme | 以 `docs/design/dark/_dark.css`（Nocturne DS）定義的深色方案 |
| Nocturne DS | 本專案深色設計系統；token 主色 `--color-primary: #9184d9`（blurple） |
| SPA | Single Page Application；本專案使用 React |
| `data-theme` | `<html>` 元素上的 HTML attribute，值 `"light"` 或 `"dark"`，控制 token 套用 |
| `prefers-color-scheme` | CSS media query，讀取 OS/瀏覽器深色偏好 |
| localStorage | 瀏覽器本地持久化儲存；用於跨頁面保存主題偏好 |
| FOUT | Flash of Unstyled Text；字型載入前以預設字型短暫呈現的視覺閃爍 |
| RTL | Right-to-Left；阿拉伯語（ar）等語系的文字排列方向 |
| Logical Properties | CSS 邏輯屬性（`*-inline-*`、`*-block-*`），自動適應 RTL/LTR 書寫方向 |
| DM Sans | 主 UI 西文字型；self-hosted bundle |
| Noto Sans | Google Fonts CJK 補足字型家族（TC / SC / JP / KR） |
| FOIT | Flash of Invisible Text；字型載入期間文字不可見 |
| FR | Functional Requirement |
| NFR | Non-Functional Requirement |
| CON | Constraint |
| BA | Business Analysis / Business Rule |

### 1.4 References

| Artifact | Path |
| --- | --- |
| Objective | `docs/formulation/objectives/o01-frontend-style-conformance.md` |
| Generation Boundary | `docs/workflow/boundaries/srs-b02-frontend-style-conformance.md` |
| Interview（intent） | `docs/workflow/interviews/i05-i01-frontend-style-conformance.md` |
| Interview（objective） | `docs/workflow/interviews/i06-o01-frontend-style-conformance.md` |
| Goal | `docs/formulation/goals/g01-frontend-style-conformance.md` |
| Intent | `docs/formulation/intents/i01-frontend-style-conformance.md` |
| Light theme spec（token 基準） | `docs/design/components.html` |
| Dark theme token spec | `docs/design/dark/_dark.css` |
| Theme toggle screen | `docs/design/personal_settings.html` |
| RTL screen sample | `docs/design/ar/login.html` |
| Design file index | `docs/design/App.html` |

### 1.5 Document Overview

本 SRS 依以下結構組織：

- §2 Overall Description — 產品背景、功能摘要、使用者類型、運行環境
- §3 Functional Requirements — 按模組分組（TOKEN / LIGHT / DARK / TOGGLE / STORE / RTL / FONT / COMP / LOCALE）
- §4 Non-Functional Requirements — PERF / CSP / A11Y / MAINT
- §5 Business Analysis / Rules — 設計契約優先規則
- §6 Interface Requirements — UI 介面基準、localStorage 介面

---

## 2. Overall Description

### 2.1 Product Perspective

React SPA（`frontend/src/`）是 Software Issue Assistant 的前端介面。前端實作先於設計契約完成，導致視覺落差。本 SRS 定義「前端向設計對齊」所需的全部技術規格，使 `docs/design/` 成為前端樣式的單一真實來源。

設計契約架構：

```
docs/design/
  *.html                  ← light theme，16 個畫面（各含 inline <style>）
  dark/_dark.css          ← Nocturne DS token（覆蓋所有畫面）
  dark/*.html             ← dark theme 畫面（引用 _dark.css）
  {locale}/*.html         ← 8 個非英文語系（文字已本地化，CSS 與英文版相同）
  dark/{locale}/*.html    ← dark + locale 組合
```

### 2.2 Product Functions

本 SRS 涵蓋以下功能群：

1. **Token 系統** — 以 CSS 自定義屬性實現 light/dark 雙主題
2. **Light Theme** — 16 個畫面對齊設計規格（桌面 + 4 個響應式斷點）
3. **Dark Theme** — 16 個畫面 Nocturne DS token 套用
4. **主題切換** — Personal Settings segmented control，即時反映
5. **主題持久化** — localStorage 跨頁面保存
6. **RTL Layout** — ar 語系完整雙向版面
7. **字型載入** — DM Sans bundle + Noto Sans CDN + 系統 fallback
8. **元件狀態** — hover / active / disabled / loading / callout / form validation
9. **多語字型** — 9 個語系正確字型呈現

### 2.3 User Classes and Characteristics

| Class | Characteristics | Relevant scope |
| --- | --- | --- |
| End User | 使用 Issue Trace Chat、File List 等 App 畫面 | §3 所有 FR |
| Admin | 使用 User Management、Audit Log、Settings 等管理畫面 | §3 所有 FR |
| Developer（downstream） | 消費本 SRS 進行 SDS / task 規劃 | 全文 |

### 2.4 Operating Environment

| Dimension | Specification |
| --- | --- |
| Browser | 現代瀏覽器（支援 CSS Custom Properties、ES6+、CSS Logical Properties） |
| Viewport | 520px 以下（mobile）至 1920px+（large desktop）；設計基準寬度 1280px |
| Primary desktop viewport | 1280px（設計稿基準） |
| Responsive breakpoints | 1040px / 820px / 720px / 520px |
| Locales | en / zh-tw / zh-cn / ja / ko / ar / es / fr / ru |
| Network | HTTP/HTTPS（Google Fonts CDN 需可達） |
| Theme | Light（預設）/ Dark / System（跟隨 OS） |

### 2.5 Design and Implementation Constraints

以下約束條件在整個 SRS 的需求中均有效，帶有穩定 Trace ID 供下游規格直接引用。

---

#### CON-DESIGN-001

**TITLE**
docs/design/ Files Are Read-Only Design Contract

**DESCRIPTION**
`docs/design/` 目錄下的所有 HTML 與 CSS 設計規格檔案須視為唯讀。本 SRS 所有功能需求的驗收基準均以「符合對應設計規格」為準；不允許修改設計檔案以配合前端實作。設計與實作出現衝突時，前端實作須調整。

**ACCEPTANCE_CRITERIA**
- 實作過程中 `docs/design/` 目錄下的任何檔案未被修改
- 視覺驗收以 `docs/design/` HTML 設計頁面的呈現為基準，而非現有前端實作

---

#### CON-CSS-001

**TITLE**
All Color References via CSS Custom Properties

**DESCRIPTION**
前端 `frontend/src/` 目錄下所有 CSS 中的色彩值，必須透過 `var(--color-*)` CSS 自定義屬性引用；不得在元件 CSS 中直接寫入 hex 色值（`#rrggbb`、`#rgb`）或不透過 token 的 RGB / HSL 色值函數。例外情形：`transparent`、`currentColor`、`inherit`（非具體色值）。

**ACCEPTANCE_CRITERIA**
- `grep -rE '#[0-9a-fA-F]{3,8}\b' frontend/src/` 對 CSS 部分無命中（排除 hex in comments 和 `background: transparent`）
- 所有色彩均來自 `:root` 或 `:root[data-theme="dark"]` 的 token 宣告，透過 `var(--color-*)` 取用

---

#### CON-LOGIC-001

**TITLE**
Horizontal Spacing Uses CSS Logical Properties Only

**DESCRIPTION**
所有水平方向的 CSS 間距、邊框、定位屬性必須使用 CSS 邏輯屬性（`padding-inline-start`、`padding-inline-end`、`margin-inline-*`、`border-inline-*`、`inset-inline-*`），不得使用方向性屬性（`padding-left`、`padding-right`、`margin-left`、`margin-right`、`border-left`、`border-right`、定位用的 `left:`、`right:`）。此約束確保 RTL layout（FR-RTL-001、FR-RTL-002）由 `dir="rtl"` 自動鏡像，無需額外覆寫。

**ACCEPTANCE_CRITERIA**
- `grep -rE '\b(padding|margin|border)-(left|right)\s*:' frontend/src/` 無命中
- 水平定位用的 `left:` / `right:` 在 RTL 相關佈局規則中不出現
- RTL 鏡像行為由 `dir="rtl"` + 邏輯屬性自動產生，不需為 ar 語系單獨撰寫 RTL 覆寫規則

---

#### CON-FRAME-001

**TITLE**
Implementation Target Is React SPA in frontend/src/

**DESCRIPTION**
本 SRS 所有需求的實作目標為位於 `frontend/src/` 的 React SPA；後端（`backend/`）不在本 SRS 修改範圍內。CSS 的具體組織方式（CSS Modules、global stylesheet、混用等）不在本約束範圍內，由 SDS 確定。

**ACCEPTANCE_CRITERIA**
- 本 SRS 引發的所有樣式變更均在 `frontend/src/` 目錄範圍內
- `backend/` 程式碼不因本 SRS 實作而修改

### 2.6 Assumptions and Dependencies

| Item | Assumption / Dependency |
| --- | --- |
| 設計檔完整性 | `docs/design/` 的 16 個畫面 × light + dark × 9 語系均已存在且穩定 |
| DM Sans 字型檔 | 可取得並能納入前端 build 作為 self-hosted bundle |
| Google Fonts 可達性 | 部署環境可連線 `fonts.googleapis.com` 和 `fonts.gstatic.com` |
| localStorage 可用性 | 現代瀏覽器預設允許；私密瀏覽或限制環境按 FR-STORE-002 降級 |
| React SPA | `frontend/src/` 採用 React，CSS 組織方式（Modules / global / 混用）待 gap analysis 確認（o01 Open Q2） |

---

## 3. Functional Requirements

> Each functional requirement is uniquely identifiable, traceable, and testable.

### 3.1 Design Token System

#### FR-TOKEN-001

**TITLE**
Light Theme CSS Custom Properties

**DESCRIPTION**
前端必須在 `:root` 選擇器定義 light theme token 集合，以 CSS 自定義屬性形式宣告，包含所有色彩 token（`--color-bg`、`--color-nav`、`--color-surface`、`--color-card`、`--color-border`、`--color-border-strong`、`--color-text`、`--color-heading`、`--color-muted`、`--color-muted-2`、`--color-primary`、`--color-primary-strong`、`--color-primary-soft`、`--color-success`、`--color-success-soft`、`--color-danger`、`--color-danger-soft`、`--color-warning`、`--color-warning-soft`）、間距 token（`--space-1` 至 `--space-8`）、圓角 token（`--radius-sm`、`--radius-md`、`--radius-lg`）及字型 token（`--font-sans`）。Token 值須與 `docs/design/components.html` inline `<style>` 中 `:root` 定義一致。

**RATIONALE**
CSS 自定義屬性提供單一來源 token 系統，使主題切換只需覆寫 `:root` 宣告，元件本身無需修改。

**ACCEPTANCE_CRITERIA**
- `:root` 定義所有列出的 token
- 色彩 token 值與 `docs/design/components.html` `:root` 一致（例：`--color-bg: #f4f1ec`、`--color-primary: #4a6fa5`）
- 間距 token：`--space-1: 4px` 至 `--space-8: 32px`（0.7× density）
- 圓角 token：`--radius-sm: 6px`、`--radius-md: 8px`、`--radius-lg: 12px`
- `--font-sans` 以 DM Sans 為首，依序含 Noto Sans TC/SC/JP/KR 及 system-ui fallback

---

#### FR-TOKEN-002

**TITLE**
Dark Theme CSS Custom Properties Override

**DESCRIPTION**
前端必須在 `:root[data-theme="dark"]` 選擇器定義 dark theme token 覆寫集合，token 名稱與 FR-TOKEN-001 中的 `:root` 完全對應，值改為 Nocturne DS 深色值。覆寫集合須涵蓋所有 light theme 中定義的色彩 token，確保套用 dark theme 後無 token 遺漏。Token 值須與 `docs/design/dark/_dark.css` 中 `:root` 定義一致。

**RATIONALE**
僅需覆寫 `:root` 下的 token 值即可切換主題，所有元件的 `var(--color-*)` 引用自動生效，無需修改元件 CSS。

**ACCEPTANCE_CRITERIA**
- `:root[data-theme="dark"]` 定義所有色彩 token 的 dark 覆寫值
- 值與 `docs/design/dark/_dark.css` `:root` 一致（例：`--color-bg: #161826`、`--color-primary: #9184d9`）
- 非色彩 token（間距、圓角、字型）不需覆寫（主題無關）
- 切換 `data-theme="dark"` 後，所有使用 `var(--color-*)` 的元素即時反映 dark token

---

#### FR-TOKEN-003

**TITLE**
System Theme Dark Token Application via prefers-color-scheme

**DESCRIPTION**
當 `<html>` 上不存在 `data-theme` attribute，且 OS/瀏覽器的 `prefers-color-scheme` 為 `dark` 時，前端必須自動套用 dark theme token。實作方式須使 dark token 覆寫在 `@media (prefers-color-scheme: dark)` 下生效，並且僅在無明確 `data-theme` 設定時作用，不干擾使用者已明確選擇的 light 或 dark 主題。

**RATIONALE**
「System」選項遵循 OS 主題偏好，無需使用者手動設定；同時允許覆蓋使用者明確選擇的主題。

**ACCEPTANCE_CRITERIA**
- 在 `@media (prefers-color-scheme: dark)` + 無 `data-theme` attribute 的條件下，dark token 生效
- `data-theme="light"` 存在時，`prefers-color-scheme: dark` 不影響 token（light 優先）
- `data-theme="dark"` 存在時，無論 `prefers-color-scheme` 值為何，dark token 皆生效

---

### 3.2 Light Theme Visual Conformance

#### FR-LIGHT-001

**TITLE**
16 Screens Light Theme Visual Match at Desktop Viewport

**DESCRIPTION**
以下 16 個畫面的前端視覺呈現，在 1280px 桌面 viewport 下，須與對應的 `docs/design/*.html` 設計規格一致，涵蓋：色彩（背景、文字、邊框、強調色）、字型（家族、大小、粗細、行高）、間距（padding / margin / gap）、元件外觀（按鈕、表格、卡片、標籤等）。

| 畫面 | 設計規格路徑 |
| --- | --- |
| Design Index | `docs/design/App.html`（設計規格導覽頁，不對應 SPA 產品路由） |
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

**RATIONALE**
設計契約是前端樣式的單一真實來源；完整視覺符合確保產品畫面一致性，並使設計規格可被後續驗收。

**ACCEPTANCE_CRITERIA**
- 各畫面在 1280px viewport 的色彩、字型、間距、元件外觀與對應設計 HTML 目視一致
- 無明顯顏色偏差（非設計指定的 hex 值）
- `font-size: 14px` 作為基準 body 字型大小（與設計頁面 `html { font-size: 14px }` 一致）

---

#### FR-LIGHT-002

**TITLE**
Responsive Breakpoints Match Design @media Rules

**DESCRIPTION**
前端在 1040px、820px、720px、520px 四個響應式斷點的 layout 行為，須與各設計頁面中對應的 `@media` 規則定義一致。body 不得出現水平捲軸；寬度超出容器的內容（表格、程式碼區塊等）必須在自身容器內水平捲動。

**RATIONALE**
使用者在不同裝置寬度下均可正常使用介面，符合設計意圖的響應式行為。

**ACCEPTANCE_CRITERIA**
- 在 1040px / 820px / 720px / 520px viewport 寬度下，layout 結構符合設計 `@media` 規則
- 各斷點下無水平 body 捲軸
- 表格等寬內容在容器 `overflow-x: auto` 內捲動，不撐開頁面

---

### 3.3 Dark Theme Visual Conformance

#### FR-DARK-001

**TITLE**
16 Screens Dark Theme Visual Match

**DESCRIPTION**
與 FR-LIGHT-001 對應的 16 個畫面，在 dark theme 下（`data-theme="dark"` 套用後），前端視覺呈現須與 `docs/design/dark/` 下的對應設計頁面一致，色彩使用 `docs/design/dark/_dark.css`（Nocturne DS）token 值。

**RATIONALE**
Dark theme 是與 light theme 並列的完整設計規格；視覺符合確保深色模式體驗的品質與一致性。

**ACCEPTANCE_CRITERIA**
- 16 個畫面在 `data-theme="dark"` 下，色彩與 Nocturne DS token 值一致（例：背景 `#161826`、主色 `#9184d9`）
- 文字、邊框、surface、card 均使用對應 dark token
- 與 light theme 相同的間距、字型、元件結構保持不變（僅色彩 token 替換）

---

#### FR-DARK-002

**TITLE**
data-theme Attribute Controls Dark Token Activation

**DESCRIPTION**
在 `<html>` 元素上設定 `data-theme="dark"` attribute，必須觸發 dark theme token 生效（FR-TOKEN-002）；移除 `data-theme="dark"` 或設為 `data-theme="light"` 則恢復 light theme token。

**RATIONALE**
以 HTML attribute 而非 CSS class 或 JavaScript 注入控制主題，使 CSS 選擇器（`:root[data-theme="dark"]`）可直接讀取，降低 JS/CSS 耦合。

**ACCEPTANCE_CRITERIA**
- `<html data-theme="dark">` 使整個頁面呈現 dark token
- `<html>` 無 `data-theme` attribute 或 `data-theme="light"` 時呈現 light token
- `data-theme` 切換為即時生效，不需頁面重整

---

### 3.4 Theme Toggle Mechanism

#### FR-TOGGLE-001

**TITLE**
Personal Settings Theme Segmented Control

**DESCRIPTION**
Personal Settings 畫面須提供主題切換的 segmented control，含三個選項：Light、Dark、System。切換後即時套用對應主題，並觸發 FR-STORE-001 的持久化邏輯。設計規格見 `docs/design/personal_settings.html` 及 `docs/design/dark/personal_settings.html`。

**RATIONALE**
Segmented control 是設計規格指定的主題切換入口；三個選項（Light / Dark / System）覆蓋所有使用情境。

**ACCEPTANCE_CRITERIA**
- Personal Settings 畫面呈現 Light / Dark / System 三選項的 segmented control
- 外觀與 `docs/design/personal_settings.html` 設計一致
- 選取後對應主題立即套用於整個 SPA

---

#### FR-TOGGLE-002

**TITLE**
Immediate Theme Reflection Across All 16 Screens Without FOIT

**DESCRIPTION**
主題切換（Light ↔ Dark ↔ System）後，16 個設計畫面的所有元素須即時反映新主題 token，不出現 Flash of Invisible Text（FOIT）或短暫閃白現象。

**RATIONALE**
即時切換確保使用者體驗流暢；避免 FOIT 確保切換時文字始終可見。

**ACCEPTANCE_CRITERIA**
- 切換主題後，頁面色彩即時更新，無延遲或閃爍
- 無 FOIT（文字不因主題切換而短暫消失）
- 切換後重新瀏覽各畫面，主題仍一致

---

#### FR-TOGGLE-003

**TITLE**
System Option Follows prefers-color-scheme

**DESCRIPTION**
當使用者選擇「System」選項時，前端必須讀取 `prefers-color-scheme` media query，在 OS/瀏覽器為深色偏好時套用 dark theme，否則套用 light theme。OS 主題變更時，若 System 選項為作用中，前端主題應隨之更新。

**RATIONALE**
System 選項讓使用者無需手動設定，自動跟隨裝置主題偏好。

**ACCEPTANCE_CRITERIA**
- 選擇 System 時，`prefers-color-scheme: dark` → dark theme；`prefers-color-scheme: light` → light theme
- OS 主題由淺色切換至深色（或反之），System 選項下的 SPA 主題即時更新
- System 選項下，`data-theme` 不設定固定值（或以 JS 動態跟隨 media query）

---

### 3.5 Theme Persistence

#### FR-STORE-001

**TITLE**
Theme Preference Persisted in localStorage

**DESCRIPTION**
使用者在 Personal Settings 選擇主題後，偏好設定須以 key `"theme"` 寫入 `localStorage`，值域為 `"light" | "dark" | "system"`。頁面載入時，前端在首次渲染前讀取 `localStorage["theme"]`，套用對應的 `data-theme` attribute 或 System 邏輯，確保主題在頁面重整後保持不變。

**RATIONALE**
純前端持久化，無後端依賴，符合 o01 Out of Scope 約束（不可依賴後端 API 保存主題偏好）。

**ACCEPTANCE_CRITERIA**
- 切換主題後，`localStorage.getItem("theme")` 返回 `"light"` / `"dark"` / `"system"` 之一
- 頁面重整後，主題恢復為上次選擇的設定
- 讀取發生在首次渲染前，避免主題閃爍

---

#### FR-STORE-002

**TITLE**
localStorage Read Failure Defaults to System

**DESCRIPTION**
若 `localStorage` 不可用（私密瀏覽模式、瀏覽器安全限制、儲存被清除），或讀取 `localStorage["theme"]` 拋出例外或返回 `null`，前端必須默默降級至 `"system"` 主題，不拋出未捕獲的例外，不呈現錯誤訊息。

**RATIONALE**
Graceful degradation 確保使用者在任何瀏覽器設定下均可使用功能，不因主題持久化失敗而破壞使用體驗。

**ACCEPTANCE_CRITERIA**
- 在禁用 localStorage 的環境下（私密瀏覽），頁面正常載入並套用 system theme
- 讀取 localStorage 的程式碼包含 try-catch，例外被靜默處理
- 降級行為不顯示任何錯誤 UI

---

### 3.6 RTL Layout

#### FR-RTL-001

**TITLE**
ar Locale Sets dir="rtl" on HTML Element

**DESCRIPTION**
當前端語系設定為 `ar`（阿拉伯語）時，必須在 `<html>` 元素上設定 `dir="rtl"` attribute。此 attribute 控制文字基本方向，並使 CSS 邏輯屬性自動反映為右至左方向。語系切換時，`dir` attribute 須同步更新。

**RATIONALE**
`dir="rtl"` 是啟用 CSS 邏輯屬性 RTL 鏡像效果的必要前提；設計規格（`docs/design/ar/`）以此為基礎。

**ACCEPTANCE_CRITERIA**
- 語系為 `ar` 時，`document.documentElement.getAttribute("dir")` 返回 `"rtl"`
- 非 `ar` 語系時，`dir` 屬性為 `"ltr"` 或不存在
- 語系切換即時更新 `dir` attribute，不需頁面重整

---

#### FR-RTL-002

**TITLE**
ar Locale RTL Layout Matches docs/design/ar/ Across 16 Screens

**DESCRIPTION**
`ar` 語系的 16 個畫面（light + dark），版面配置須符合 `docs/design/ar/` 及 `docs/design/dark/ar/` 對應設計頁面的 RTL 視覺呈現，包含：側邊欄位置鏡像、表格欄位順序、icon 方向、導覽結構等所有水平排列元素。

**RATIONALE**
完整 RTL layout（i05 Q2=A）確保阿拉伯語使用者獲得符合閱讀習慣的介面。

**ACCEPTANCE_CRITERIA**
- `ar` 語系下，側邊欄、topline、workspace 等主要佈局元素的水平位置與 `docs/design/ar/` 一致
- 表格欄位順序、icon 方向（返回箭頭等）正確鏡像
- 所有水平排列元件的左右方向均符合 RTL 視覺

---

### 3.7 Font Loading

#### FR-FONT-001

**TITLE**
DM Sans Self-Hosted as Primary UI Font Bundle

**DESCRIPTION**
DM Sans 字型必須以 self-hosted bundle 形式納入前端 build，作為主要 UI 西文字型，無需外部 CDN 請求即可使用。Bundle 需包含至少 Regular（400）與 Medium（500）字重。

**RATIONALE**
Self-hosted bundle 避免外部 CDN 依賴，防止 FOUT（見 NFR-PERF-001），確保主字型在任何網路環境下均可用。（i06 Q1=C）

**ACCEPTANCE_CRITERIA**
- 網路請求中不出現對 Google Fonts 或其他 CDN 的 DM Sans 請求
- 頁面載入時，主要文字以 DM Sans 呈現，無明顯 font swap
- Bundle 包含 Regular + Medium 字重（至少）

---

#### FR-FONT-002

**TITLE**
Noto Sans CJK Loaded via Google Fonts CDN

**DESCRIPTION**
Noto Sans TC（繁體中文）、Noto Sans SC（簡體中文）、Noto Sans JP（日文）、Noto Sans KR（韓文）須透過 Google Fonts CDN 載入，作為各語系的 CJK 字元補足字型。CDN 請求需符合 NFR-CSP-001 的 CSP 設定。

**RATIONALE**
Noto Sans 各語系字型體積龐大（各數 MB），CDN 載入利用瀏覽器快取機制，避免過度增加 bundle 大小。（i06 Q1=C）

**ACCEPTANCE_CRITERIA**
- zh-tw 語系下，CJK 字元以 Noto Sans TC 渲染
- zh-cn 語系下，CJK 字元以 Noto Sans SC 渲染
- ja 語系下，日文字元以 Noto Sans JP 渲染
- ko 語系下，韓文字元以 Noto Sans KR 渲染
- 相應的 Google Fonts CDN 請求出現在網路記錄中

---

#### FR-FONT-003

**TITLE**
Arabic and Cyrillic Text Use System Font Fallback

**DESCRIPTION**
阿拉伯文（ar 語系）與 Cyrillic 字元（如 ru 語系）不額外載入字型；`--font-sans` 的 fallback 鏈中須包含 `system-ui` 或等效的系統字型，使這些字元以使用者裝置的系統字型呈現。

**RATIONALE**
阿拉伯文與 Cyrillic 字型體積龐大且需求多樣，系統字型 fallback 無需額外載入即可提供可用的文字呈現。（i06 Q1=C）

**ACCEPTANCE_CRITERIA**
- `ar` 語系下，阿拉伯文字元以系統字型呈現，無 404 字型請求
- `ru` 語系下，Cyrillic 字元正確顯示
- `--font-sans` 的 fallback 含 `system-ui` 或等效的系統通用字型

---

### 3.8 Component States

#### FR-COMP-001

**TITLE**
Hover, Active, Disabled States Match Component Spec

**DESCRIPTION**
所有互動元件（按鈕、連結、輸入框、表格列、導覽項目等）的 `:hover`、`:active`（pressed）、`[disabled]` / `:disabled` 視覺狀態，須符合 `docs/design/components.html` 中對應的設計規格（色彩、透明度、游標等）。

**RATIONALE**
元件狀態是使用者互動回饋的基礎；符合設計規格確保整體 UI 一致性。

**ACCEPTANCE_CRITERIA**
- Button hover：背景色、文字色符合 `docs/design/components.html` 定義
- Button active/pressed：視覺反饋符合設計規格
- Disabled 狀態：降低 opacity 或使用 muted 色彩，游標為 `not-allowed`
- 各互動元件的狀態色彩透過 `var(--color-*)` 取得

---

#### FR-COMP-002

**TITLE**
Loading States (Skeleton, Spinner) Match Component Spec

**DESCRIPTION**
Skeleton（骨架屏）與 Spinner（載入圈）的視覺呈現須符合 `docs/design/components.html` 中的設計規格，包含尺寸、色彩（使用 token）、動畫行為。

**RATIONALE**
Loading 狀態是使用者等待期間的關鍵體驗；規格一致確保視覺品質。

**ACCEPTANCE_CRITERIA**
- Skeleton 動畫色彩使用 design token（`var(--color-border)` 或等效）
- Spinner 尺寸與動畫速度符合設計規格
- Light / dark 兩主題下 loading 狀態均正確呈現

---

#### FR-COMP-003

**TITLE**
Callout States (Error, Success, Warning) Match Component Spec

**DESCRIPTION**
Error callout、Success callout、Warning callout 的視覺呈現（背景色、文字色、邊框色、icon）須符合 `docs/design/components.html` 中的設計規格，色彩透過對應 token（`--color-danger`、`--color-success`、`--color-warning` 等）取得。

**RATIONALE**
Callout 是系統回饋的主要視覺語言；規格一致確保使用者能正確識別訊息類型。

**ACCEPTANCE_CRITERIA**
- Error callout 使用 `--color-danger` 和 `--color-danger-soft`
- Success callout 使用 `--color-success` 和 `--color-success-soft`
- Warning callout 使用 `--color-warning` 和 `--color-warning-soft`
- Light / dark 兩主題下均正確呈現

---

#### FR-COMP-004

**TITLE**
Form Validation States Match Design Spec

**DESCRIPTION**
表單輸入框的驗證錯誤狀態（error border、error message）視覺呈現須符合設計規格，包含 error border 色彩（`--color-danger`）、錯誤訊息文字色彩及位置。

**RATIONALE**
表單驗證回饋是使用者輸入流程的關鍵；一致的錯誤呈現降低認知負荷。

**ACCEPTANCE_CRITERIA**
- 驗證錯誤時，輸入框邊框以 `--color-danger` 標示
- 錯誤訊息顯示於輸入框下方，文字色符合設計規格
- Light / dark 兩主題下均正確呈現

---

### 3.9 Multi-locale Support

#### FR-LOCALE-001

**TITLE**
9 Locales Render Correct Fonts in Light and Dark Themes

**DESCRIPTION**
所有 9 個語系（en / zh-tw / zh-cn / ja / ko / ar / es / fr / ru）在 light 與 dark 兩主題下，各語系的字元須以對應的正確字型呈現，不出現缺字（tofu）或回退至不適合的字型。

**RATIONALE**
多語字型支援是產品服務多語系使用者的基本前提；缺字或錯誤字型會影響可讀性與信任感。

**ACCEPTANCE_CRITERIA**
- en：DM Sans 正確呈現
- zh-tw：繁體字元以 Noto Sans TC 呈現
- zh-cn：簡體字元以 Noto Sans SC 呈現
- ja：日文字元以 Noto Sans JP 呈現
- ko：韓文字元以 Noto Sans KR 呈現
- ar：阿拉伯文字元以系統字型呈現，RTL 方向正確
- es / fr / ru：拉丁 / Cyrillic 字元正確呈現，無缺字
- 各語系在 light + dark 主題下均不出現方塊符號（tofu）

---

## 4. Non-Functional Requirements

### 4.1 Performance

#### NFR-PERF-001

**TITLE**
DM Sans Self-hosted Bundle Prevents FOUT

**DESCRIPTION**
主要 UI 字型 DM Sans 以 self-hosted 方式載入，須確保在正常網路條件下不出現 Flash of Unstyled Text（FOUT）。字型檔應與頁面資源同源，避免 DNS lookup + TCP 連線的額外延遲影響首次渲染。

**ACCEPTANCE_CRITERIA**
- 正常網路條件下，DM Sans 在首次可見內容渲染（FCP）前已載入
- 無可觀察到的字型替換閃爍（FOUT）
- 字型載入不依賴外部 CDN 請求

---

### 4.2 Security

#### NFR-CSP-001

**TITLE**
CSP Allows Google Fonts for Noto Sans

**DESCRIPTION**
應用程式的 Content Security Policy（CSP）必須在 `font-src` 指令中放行 `https://fonts.googleapis.com` 與 `https://fonts.gstatic.com`，以允許 Noto Sans 系列字型（FR-FONT-002）從 Google Fonts CDN 載入。

**RATIONALE**
Noto Sans CDN 載入需要 `fonts.googleapis.com`（stylesheet）和 `fonts.gstatic.com`（字型二進位）兩個來源。嚴格 CSP 若未放行這兩個 domain，字型請求將被封鎖。（i06 §4.1 CSP 影響）

**ACCEPTANCE_CRITERIA**
- CSP `font-src` 包含 `https://fonts.googleapis.com` 和 `https://fonts.gstatic.com`
- 瀏覽器 console 無 CSP font 阻擋錯誤
- Noto Sans 字型請求成功回應 200

---

### 4.3 Reliability

> 本 SRS 範圍內的可靠性需求由 FR-STORE-002（localStorage 讀取失敗降級）涵蓋，無額外獨立 NFR。

---

### 4.4 Usability

#### NFR-A11Y-001

**TITLE**
:focus-visible Focus Ring on All Interactive Elements

**DESCRIPTION**
所有可互動元素（按鈕、連結、輸入框、選取控制項等）在獲得鍵盤焦點時，必須呈現以下焦點環樣式：`outline: 2px solid var(--color-primary); outline-offset: 2px`，套用於 `:focus-visible` 偽類。禁止使用 `outline: none` 移除瀏覽器預設焦點環而不提供替代樣式。

**RATIONALE**
可見焦點環是鍵盤使用者和輔助技術使用者導覽介面的基本可及性需求；以 `var(--color-primary)` 實作確保 light / dark 兩主題下均有對應色彩（i05 scope 已確認）。

**ACCEPTANCE_CRITERIA**
- 使用 Tab 鍵導覽時，所有互動元素顯示焦點環
- 焦點環樣式：`outline: 2px solid var(--color-primary); outline-offset: 2px`
- Light theme：焦點環色為 `#4a6fa5`；Dark theme：焦點環色為 `#9184d9`
- 無元件全域套用 `outline: none` 而未提供 `:focus-visible` 替代

---

### 4.5 Maintainability

#### NFR-MAINT-001

**TITLE**
No Hardcoded Hex Color Values in Frontend CSS

**DESCRIPTION**
前端 `frontend/src/` 目錄下的所有 CSS 檔案（含 CSS Modules、global stylesheets、inline styles），不得包含硬編碼的 hex 色彩值（如 `#4a6fa5`、`rgba(74, 111, 165, 0.5)` 等）。所有色彩引用必須透過 `var(--color-*)` CSS 自定義屬性取得。

**RATIONALE**
硬編碼 hex 值使主題切換失效（dark theme 需覆寫 `:root` token，但 hardcoded 值不受覆寫影響），且增加後續 token 維護成本。可透過 `grep` 快速驗證。

**ACCEPTANCE_CRITERIA**
- `grep -rE '#[0-9a-fA-F]{3,6}' frontend/src/` 無 CSS 色值命中
- `grep -rE 'rgba?\(' frontend/src/` 無 hardcoded color 命中（允許 `var()` 包裝的形式）
- 可有例外：背景 `transparent`、`currentColor`、`inherit`（非具體色值）

---

#### NFR-MAINT-002

**TITLE**
ar Locale CSS Uses No Directional Left/Right Properties

**DESCRIPTION**
前端 `ar` 語系相關的 CSS 規則，不得使用方向性的水平屬性：`padding-left`、`padding-right`、`margin-left`、`margin-right`、`border-left`、`border-right`、`left`（定位）、`right`（定位）。所有水平間距、邊框、定位須改用 CSS 邏輯屬性（`padding-inline-start`、`padding-inline-end`、`margin-inline-*`、`border-inline-*`、`inset-inline-*`）。

**RATIONALE**
RTL layout 要求水平方向自動鏡像。使用 `left/right` 硬編碼的屬性在 `dir="rtl"` 下不會自動鏡像，須逐一覆寫；邏輯屬性自動跟隨書寫方向，維護成本更低。（i05 Q2=A：完整 RTL 邏輯屬性）

**ACCEPTANCE_CRITERIA**
- 針對 `ar` 語系的 CSS 規則中，`grep -rE '(padding|margin|border)-(left|right)' frontend/src/` 無命中
- 定位屬性 `left:` / `right:` 不用於 RTL 相關佈局
- RTL 鏡像行為由 `dir="rtl"` + 邏輯屬性自動產生，無需額外 RTL 覆寫規則

---

### 4.6 Portability

> 本 SRS 範圍的可攜性由 CON-FRAME-001（React SPA）涵蓋。無額外獨立 NFR。

---

## 5. Business Analysis / Rules

#### BA-CONTRACT-001

**TRACE ID**
`BA-CONTRACT-001`

**DESCRIPTION**
`docs/design/` HTML 檔案是本專案前端 UI 樣式的單一真實來源（Single Source of Truth）。當前端實作與設計規格出現衝突時，設計規格優先；前端實作須調整以符合設計，而非以實作覆蓋設計。

此規則適用於本 SRS 涵蓋的所有 16 個畫面、light + dark 雙主題、9 個語系。`docs/design/` 的設計檔案本身視為唯讀，不在本 SRS 的修改範圍內。

**ACCEPTANCE_CRITERIA**
- 所有 FR 的驗收條件以「符合 `docs/design/`」為基準，而非「符合現有前端實作」
- 實作工作遇到設計與現有前端不一致時，採設計規格為準
- 不在本 SRS 的修改許可範圍內修改 `docs/design/` 中的任何檔案

---

## 6. Interface Requirements

### 6.1 User Interface

本 SRS 的 UI 規格由 `docs/design/` 設計契約定義（FR-LIGHT-001、FR-DARK-001 及各元件 FR）。設計 HTML 檔案精確指定所有畫面的色彩、字型、間距、元件外觀與互動狀態；SRS 不重複定義這些細節，而是要求「符合設計契約」。

主題切換 UI 入口：`docs/design/personal_settings.html` 中的 Theme segmented control（FR-TOGGLE-001）。

---

### 6.2 API Interfaces

> 不在本 SRS 範圍內。前端樣式對齊不需要後端 API 變更（o01 Out of Scope：後端 API 契約）。

---

### 6.3 Data Interfaces

#### localStorage Theme Interface

**DESCRIPTION**
主題偏好的客戶端儲存介面。

**DATA_SCHEMA**

| Field | Value |
| --- | --- |
| Key | `"theme"` |
| Type | string |
| Valid values | `"light"` \| `"dark"` \| `"system"` |
| Default（read failure） | `"system"` |

**DIRECTION**
Write：使用者在 Personal Settings 切換主題時，前端寫入 `localStorage`。
Read：頁面載入時，前端在首次渲染前讀取，套用對應 `data-theme` attribute 或 System 邏輯。

**ERROR_HANDLING**
讀取或寫入拋出例外時，靜默捕獲，降級至 `"system"` 主題（FR-STORE-002）。不顯示錯誤 UI，不重試。

---

## 7. Open Questions

以下問題不阻擋 SRS 使用，但應在對應 task 開始前解決：

| # | 問題 | 負責方 | 狀態 | 處理層級 |
| --- | --- | --- | --- | --- |
| 1 | Gap 規模：現行 `frontend/src/` 與設計的樣式差異範圍（需 gap analysis） | AI | open | task t01 開始前 |
| 2 | 現有 CSS 架構：CSS Modules / global / Tailwind / 混用？影響 token 導入策略 | AI | open | task t01 |
| 3 | Visual regression testing：是否引入 Playwright 截圖比對？ | human | open | STS 規格時 |

---

## 8. Requirement Traceability Matrix

| Trace ID | Title | Source（o01 SC / i05 / i06） |
| --- | --- | --- |
| FR-TOKEN-001 | Light Theme CSS Custom Properties | o01 §5.1 SC1 |
| FR-TOKEN-002 | Dark Theme CSS Custom Properties Override | o01 §5.1 SC2，§3.1 |
| FR-TOKEN-003 | System Theme Dark Token via prefers-color-scheme | o01 §5.1 SC3，i05 Q1=A |
| FR-LIGHT-001 | 16 Screens Light Theme Match at Desktop | o01 §5.2 SC5 |
| FR-LIGHT-002 | Responsive Breakpoints Match @media Rules | o01 §5.2 SC6，§3.8 |
| FR-DARK-001 | 16 Screens Dark Theme Match | o01 §5.3 SC7，i05 Q1=A |
| FR-DARK-002 | data-theme Controls Dark Token Activation | o01 §3.3，§5.1 SC2 |
| FR-TOGGLE-001 | Personal Settings Theme Segmented Control | o01 §5.6 SC15，§3.4 |
| FR-TOGGLE-002 | Immediate Theme Reflection Without FOIT | o01 §5.3 SC8 |
| FR-TOGGLE-003 | System Option Follows prefers-color-scheme | o01 §3.4，§5.1 SC3 |
| FR-STORE-001 | Theme Persisted in localStorage | o01 §5.6 SC16，i06 Q2=A |
| FR-STORE-002 | localStorage Failure Defaults to System | i06 §4.2（read failure） |
| FR-RTL-001 | ar Locale Sets dir="rtl" | o01 §3.6，i05 Q2=A |
| FR-RTL-002 | ar Locale RTL Layout Matches docs/design/ar/ | o01 §5.4 SC10，i05 Q2=A |
| FR-FONT-001 | DM Sans Self-hosted Bundle | i06 Q1=C（混用策略） |
| FR-FONT-002 | Noto Sans CJK via Google Fonts CDN | i06 Q1=C，i06 §4.1 |
| FR-FONT-003 | Arabic and Cyrillic System Font Fallback | i06 Q1=C，i06 §4.1 |
| FR-COMP-001 | Hover, Active, Disabled States | o01 §3.7，§5.5 SC13 |
| FR-COMP-002 | Loading States (Skeleton, Spinner) | o01 §3.7，§5.5 SC14 |
| FR-COMP-003 | Callout States (Error, Success, Warning) | o01 §3.7，§5.5 SC14 |
| FR-COMP-004 | Form Validation States | o01 §3.7 |
| FR-LOCALE-001 | 9 Locales Correct Fonts | o01 §5.4 SC9，§3.5 |
| NFR-PERF-001 | DM Sans Bundle Prevents FOUT | i06 Q1=C（rationale） |
| NFR-CSP-001 | CSP Allows Google Fonts | i06 §4.1（CSP 影響） |
| NFR-A11Y-001 | :focus-visible Focus Ring | o01 §3.7，§5.5 SC12，§4 |
| NFR-MAINT-001 | No Hardcoded Hex in CSS | o01 §5.1 SC4，§4 |
| NFR-MAINT-002 | ar No Left/Right Directional Properties | o01 §5.4 SC11，i05 Q2=A |
| CON-DESIGN-001 | docs/design/ Files Are Read-only | o01 §4，BA-CONTRACT-001 |
| CON-CSS-001 | All Colors via var(--color-*) | o01 §4 |
| CON-LOGIC-001 | Logical Properties for All Horizontal Spacing | o01 §4，i05 Q2=A |
| CON-FRAME-001 | React SPA (frontend/src/) | o01 §4，i01 §3 |
| BA-CONTRACT-001 | docs/design/ Is Single Source of Truth | g01 §3，o01 §4 |
