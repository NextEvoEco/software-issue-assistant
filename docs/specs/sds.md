---
id: "sds-o01-frontend-style-conformance"
document: "Software Design Specification — Frontend Style Conformance"
version: "1.0.0"
status: "confirmed"
requirements_baseline: srs
author: human user
generate: AI Model
owner_role: system-designer
refs:
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  boundary: "docs/workflow/boundaries/sds-b02-frontend-style-conformance.md"
  requirements_baseline: "docs/specs/srs.md"
  interview:
    - "docs/workflow/interviews/i05-i01-frontend-style-conformance.md"
    - "docs/workflow/interviews/i06-o01-frontend-style-conformance.md"
  impact_report: null
  upstream:
    - "docs/specs/srs.md"
  primary: "docs/specs/srs.md"
  related:
    - "docs/design/components.html"
    - "docs/design/dark/_dark.css"
    - "docs/design/personal_settings.html"
    - "docs/design/ar/login.html"
created: "2026-09-09"
updated: "2026-09-09"
---

# Software Design Specification (SDS)

> Generation Boundary: `docs/workflow/boundaries/sds-b02-frontend-style-conformance.md`
> This document must remain within its target Boundary and preserve Objective and upstream refs.

> **SDS Primary Focus:**
> - Abstract component responsibilities and interactions
> - System architecture concepts and design principles
> - Interface contracts at the conceptual level
> - Cross-cutting concerns and error handling strategies
>
> **Implementation Details are delegated to:**
> - **CAS** — language-specific architecture constraints and concrete patterns
> - **CIS** — implementation decision rationale and framework choices
> - **CSS** — file organization, code structure, naming conventions
>
> **SDS intentionally excludes:** programming language syntax, framework API calls,
> file-level organization, concrete algorithms, deployment packaging details.

---

## Change History

| Version | Date | Author | Description |
| --- | --- | --- | --- |
| 1.0.0 | 2026-09-09 | AI Model | Initial generation from SRS v1.0.0 + o01 |

---

## 1. Purpose & Scope

### 1.1 Purpose

本 SDS 將 SRS（`docs/specs/srs.md`）中的 32 個需求轉換為 React SPA 前端樣式系統的抽象設計。設計涵蓋 CSS 自定義屬性 token 架構、主題切換與持久化機制、RTL 雙向 layout 策略、字型載入架構，以及 16 個設計畫面的元件層責任。

所有設計項目保持抽象且實作中立，供下游 CAS / CIS / CSS 規格作為設計依據。

### 1.2 Scope

| 維度 | 設計涵蓋 |
| --- | --- |
| Token 系統 | CSS 自定義屬性 token 架構（light / dark 雙組） |
| 主題切換 | data-theme attribute 驅動的主題應用機制 |
| 主題持久化 | localStorage 介面設計（key / value / 失敗策略） |
| RTL | dir attribute + CSS 邏輯屬性的雙向 layout 策略 |
| 字型 | 混合載入策略（本機 bundle + CDN + 系統 fallback） |
| 畫面層 | 16 個畫面的 Screen Component Set 抽象責任 |
| 元件狀態 | Interactive states（hover / focus / disabled / loading / callout） |
| 橫切關注 | Token 合規、無障礙焦點環、邏輯屬性、響應式斷點 |
| 錯誤降級 | localStorage 失敗、字型 CDN 失敗的降級策略 |
| 操作設計 | DM Sans bundle 納入 build、CSP 設定 |

**不涵蓋：** 後端 API、CAS/CIS/CSS 規格內容、STS 測試策略。

---

## 2. Design Overview

#### SDS-DES-001

**TITLE**
CSS Custom Property Token Architecture

**DESCRIPTION**
系統採用 CSS 自定義屬性（CSS Custom Properties）作為設計 token 的唯一傳遞機制。所有色彩、間距、圓角、字型等視覺值透過語意命名的 token 表達，定義於文件根元素的 CSS 作用域，並由所有元件透過 `var()` 函數引用。

Token 組分為兩組：
- **Light token 組**：定義於文件根作用域，作為預設值
- **Dark token 組**：定義為文件根元素特定狀態下的覆寫值；切換時僅覆寫 token 宣告，不修改任何元件規則

此架構確保主題切換為單一宣告層的替換操作，所有元件的 `var()` 引用自動繼承新值，無需逐一修改元件樣式。

**TRACE**
- SRS: FR-TOKEN-001, FR-TOKEN-002, CON-CSS-001, BA-CONTRACT-001

---

#### SDS-DES-002

**TITLE**
Data-Theme Attribute as Theme Application Mechanism

**DESCRIPTION**
主題狀態由文件根元素（`<html>`）上的 `data-theme` attribute 表達。CSS token 覆寫規則以此 attribute 作為選擇器條件，在不依賴 JavaScript 運行時的前提下，透過純 CSS 級聯實現主題切換。

Theme Manager 元件（SDS-COMP-002）負責讀取 / 設定此 attribute。三種主題模式：
- **Light**：`data-theme="light"` 或 attribute 缺席（預設 light token）
- **Dark**：`data-theme="dark"`（dark token 覆寫生效）
- **System**：`data-theme` 缺席，由 CSS media query（`prefers-color-scheme: dark`）驅動 dark token 覆寫

此機制確保頁面初次渲染前即可確定主題，避免主題切換閃爍（FOIT）。

**TRACE**
- SRS: FR-DARK-002, FR-TOGGLE-002, FR-TOGGLE-003, FR-TOKEN-003

---

#### SDS-DES-003

**TITLE**
CSS Logical Properties as Bidirectional Layout Strategy

**DESCRIPTION**
RTL（右至左）layout 支援透過 CSS 邏輯屬性（Logical Properties）實現，而非為 RTL 語系撰寫獨立的 CSS 覆寫規則。水平方向的間距、邊框、定位均使用 `*-inline-*`（行內軸）邏輯變體，垂直方向使用 `*-block-*`（區塊軸）邏輯變體。

文件根元素的 `dir` attribute（`"ltr"` / `"rtl"`）由 Locale & Direction Manager 元件（SDS-COMP-003）依語系設定。CSS 邏輯屬性自動根據 `dir` 的值決定實際的物理方向，使同一組 CSS 規則在 LTR 和 RTL 兩個方向下均正確呈現，不需重複撰寫。

此設計使 RTL 支援內建於所有元件的 CSS 設計原則中，而非作為後處理覆寫層。

**TRACE**
- SRS: FR-RTL-001, FR-RTL-002, CON-LOGIC-001, NFR-MAINT-002

---

#### SDS-DES-004

**TITLE**
Mixed Font Loading Architecture

**DESCRIPTION**
字型載入採用混合策略，依字型家族的體積與用途分配載入機制：

| 字型 | 載入策略 | 設計理由 |
| --- | --- | --- |
| DM Sans（主 UI 字型） | 本機 bundle，與前端資源同源 | 體積小（~50–80 KB）；bundle 確保無 FOUT；無外部依賴 |
| Noto Sans TC / SC / JP / KR（CJK 補足） | 外部字型服務 CDN | 各自體積龐大（數 MB）；CDN 利用瀏覽器快取；按語系按需請求 |
| 阿拉伯文 / Cyrillic（ar / ru 等） | 系統字型 fallback | 無額外載入；裝置通常已預裝；避免 bundle 體積負擔 |

字型 stack（`--font-sans` token）以 DM Sans 為主，後接 CJK Noto Sans 家族，最後為系統字型通用 fallback，確保各語系字元均有字型覆蓋。

**TRACE**
- SRS: FR-FONT-001, FR-FONT-002, FR-FONT-003, NFR-PERF-001

---

## 3. Design Components

### 3.1 Theme & Token System

#### SDS-COMP-001

**TITLE**
Token Repository

**DESCRIPTION**
Token Repository 是 CSS 設計 token 的宣告層，提供系統中所有視覺值的唯一定義來源。它不是一個運行時元件，而是一個 CSS 規則集合，在文件根作用域宣告 light token 組，並在文件根元素的 dark 主題狀態下宣告 dark token 覆寫組。

Token 覆蓋的類別：
- **色彩 token**（`--color-*`）：背景、表面、文字、邊框、主色、狀態色（success / danger / warning）
- **間距 token**（`--space-1` 至 `--space-8`）：0.7× density scale
- **圓角 token**（`--radius-sm / md / lg`）
- **字型 token**（`--font-sans`）：DM Sans 為首的字型 stack

所有元件必須透過 `var(--token-name)` 取用 Token Repository 中的值；Token Repository 本身不消費其他元件的輸出。

**RESPONSIBILITIES**
- 宣告完整的 light theme token 組（文件根作用域預設值）
- 宣告完整的 dark theme token 覆寫組（文件根元素 dark 狀態選擇器）
- 在無 `data-theme` 且 `prefers-color-scheme: dark` 時，透過 CSS media query 提供 dark token 覆寫

**INTERACTIONS**
- **提供給（Provides to）**：Screen Component Set（SDS-COMP-005）、Component State Layer（SDS-COMP-006）、所有需要視覺值的元件
- **受控於（Controlled by）**：Theme Manager（SDS-COMP-002）設定文件根元素狀態，觸發 Token Repository 的 dark 覆寫規則

**TRACE**
- SRS: FR-TOKEN-001, FR-TOKEN-002, FR-TOKEN-003, CON-CSS-001

---

#### SDS-COMP-002

**TITLE**
Theme Manager

**DESCRIPTION**
Theme Manager 是主題狀態的唯一控制者，負責讀取持久化的偏好、設定文件根元素的 `data-theme` attribute、監聽系統主題變化，並在使用者切換主題時更新持久化儲存。

Theme Manager 持有三個主題模式的狀態機：
- **Light mode**：強制套用 light token，不受系統偏好影響
- **Dark mode**：強制套用 dark token，不受系統偏好影響
- **System mode**：跟隨 `prefers-color-scheme`；OS 主題變更時自動更新

主題切換由 Theme segmented control（位於 Personal Settings 畫面）觸發；切換事件進入 Theme Manager 後，同步更新文件根元素 attribute 與持久化儲存。

**RESPONSIBILITIES**
- 在應用程式初始化時讀取持久化的主題偏好（SDS-INT-002）
- 將讀取到的偏好對應為文件根元素 `data-theme` 狀態
- 在讀取失敗時降級至 system 模式（SDS-ERR-001）
- 提供主題切換介面供 Personal Settings 元件調用
- 在主題切換後寫入持久化儲存（SDS-INT-002）
- 在 system 模式下監聽 OS 主題變更事件，動態更新文件根元素狀態

**INTERACTIONS**
- **讀取（Reads from）**：Theme Persistence Interface（SDS-INT-002），於初始化時讀取
- **寫入（Writes to）**：Theme Persistence Interface（SDS-INT-002），於切換時寫入
- **控制（Controls）**：文件根元素 `data-theme` attribute
- **提供介面給（Exposes interface to）**：Personal Settings Screen（用於 segmented control 互動）
- **監聽（Listens to）**：OS `prefers-color-scheme` 變更事件（system 模式下）
- **觸發（Triggers）**：Token Repository dark 覆寫規則（透過 `data-theme` attribute 驅動 CSS 級聯）

**TRACE**
- SRS: FR-TOGGLE-001, FR-TOGGLE-002, FR-TOGGLE-003, FR-STORE-001, FR-STORE-002, FR-DARK-002

---

### 3.2 Locale & Direction System

#### SDS-COMP-003

**TITLE**
Locale & Direction Manager

**DESCRIPTION**
Locale & Direction Manager 負責將應用程式的當前語系對應為視覺呈現所需的方向性設定（`dir` attribute）與字型配置資訊，確保各語系在 layout 和字型上正確呈現。

它維護語系到配置的對應關係：
- 語系 `ar` → `dir="rtl"`；字型 fallback 使用系統字型（阿拉伯文）
- 語系 `zh-tw` → `dir="ltr"`；補足字型 Noto Sans TC
- 語系 `zh-cn` → `dir="ltr"`；補足字型 Noto Sans SC
- 語系 `ja` → `dir="ltr"`；補足字型 Noto Sans JP
- 語系 `ko` → `dir="ltr"`；補足字型 Noto Sans KR
- 其他語系（en / es / fr / ru）→ `dir="ltr"`；依賴 DM Sans + 系統字型

語系變更時，Locale & Direction Manager 更新文件根元素的 `dir` attribute，並將字型需求傳遞給 Font Loader（SDS-COMP-004）。

**RESPONSIBILITIES**
- 依語系設定文件根元素的 `dir` attribute（`"ltr"` 或 `"rtl"`）
- 維護語系到 CJK 補足字型的對應表（Locale Configuration Interface，SDS-INT-003）
- 在語系切換時通知 Font Loader 需要的字型集合

**INTERACTIONS**
- **控制（Controls）**：文件根元素 `dir` attribute
- **通知（Notifies）**：Font Loader（SDS-COMP-004）當前語系的字型需求
- **消費（Consumes）**：Locale Configuration Interface（SDS-INT-003）

**TRACE**
- SRS: FR-RTL-001, FR-LOCALE-001

---

#### SDS-COMP-004

**TITLE**
Font Loader

**DESCRIPTION**
Font Loader 負責管理應用程式所需的字型資源，依字型類型採用不同的載入策略：

**本機 bundle 策略（DM Sans）**：DM Sans 作為應用程式 build 資產的一部分，與其他前端資源同源載入，無需外部請求，確保主 UI 字型在任何網路條件下均可用且無 FOUT。

**CDN 載入策略（Noto Sans 系列）**：CJK 補足字型透過 Font CDN Interface（SDS-INT-004）按需請求；Font Loader 依 Locale & Direction Manager 提供的語系需求，選擇性請求對應的字型家族，利用瀏覽器快取機制避免重複下載。

**系統 fallback 策略（阿拉伯文、Cyrillic）**：透過字型 stack 最後的系統通用字型 fallback 處理，Font Loader 不為這些語系發起任何主動請求。

Font Loader 不直接感知語系或 UI 狀態，僅回應 Locale & Direction Manager 的字型需求。

**RESPONSIBILITIES**
- 確保 DM Sans bundle 在應用程式初始化時可用
- 依需求向 Font CDN Interface 請求 Noto Sans 系列字型
- 在 CDN 請求失敗時記錄降級並回退系統字型（SDS-ERR-002）

**INTERACTIONS**
- **接收需求自（Receives requests from）**：Locale & Direction Manager（SDS-COMP-003）
- **消費（Consumes）**：Font CDN Interface（SDS-INT-004）
- **提供資源給（Provides resources to）**：Screen Component Set（SDS-COMP-005）、Token Repository（透過 `--font-sans` token 使用 DM Sans）

**TRACE**
- SRS: FR-FONT-001, FR-FONT-002, FR-FONT-003, NFR-PERF-001, NFR-CSP-001

---

### 3.3 Screen & Component Layer

#### SDS-COMP-005

**TITLE**
Screen Component Set

**DESCRIPTION**
Screen Component Set 是 16 個設計畫面的集合，每個畫面對應一個獨立的 UI 頁面（Auth 4 個、App 5 個、Admin 4 個、User 1 個、Reference 1 個、Design Index 1 個）。各畫面元件的視覺規格以 `docs/design/` 中對應的 HTML 設計頁面為唯一基準。

Screen Component Set 的設計責任：
- 所有色彩、間距、圓角、字型透過 Token Repository（SDS-COMP-001）的 `var(--token-*)` 取用；不包含 hardcoded 視覺值
- 水平 layout 屬性使用 CSS 邏輯屬性（CON-LOGIC-001），使 RTL 鏡像自動生效
- 響應式行為在 1040 / 820 / 720 / 520px 四個斷點下符合各設計頁面的 `@media` 規則
- 在 light 與 dark 兩主題下均正確呈現（由 Token Repository 的 token 切換驅動）

設計索引頁（`docs/design/App.html`）不對應產品 SPA 路由；task 規劃時確認是否需要對應的前端 Index 頁面。

**RESPONSIBILITIES**
- 忠實呈現各設計頁面在 1280px 桌面 viewport 下的視覺規格
- 在所有響應式斷點下維持正確的 layout 結構
- 消費 Token Repository 提供的 token，不引入獨立色彩值
- 在 RTL 模式（`dir="rtl"`）下正確鏡像水平 layout 元素

**INTERACTIONS**
- **消費（Consumes）**：Token Repository（SDS-COMP-001）提供的 token 值
- **繼承（Inherits）**：文件根元素的 `dir` attribute（由 Locale & Direction Manager 設定）
- **包含（Contains）**：Component State Layer（SDS-COMP-006）提供的互動狀態

**TRACE**
- SRS: FR-LIGHT-001, FR-LIGHT-002, FR-DARK-001, CON-DESIGN-001, CON-FRAME-001, BA-CONTRACT-001

---

#### SDS-COMP-006

**TITLE**
Component State Layer

**DESCRIPTION**
Component State Layer 定義跨所有互動元件的視覺狀態設計，包含：

| 狀態 | 設計責任 |
| --- | --- |
| Hover | 輕微色彩或背景變化，透過 token 取得 |
| Active / Pressed | 明確的按下回饋，透過 token 取得較深色值 |
| Focus（`:focus-visible`） | 標準焦點環：`2px solid var(--color-primary)`，offset 2px |
| Disabled | 降低對比度（opacity 或 muted token），cursor 語意變更 |
| Loading — Skeleton | 以邊框色 token 呈現佔位骨架，含脈衝動畫 |
| Loading — Spinner | 旋轉動畫元素，色彩透過 primary token 取得 |
| Callout — Error | 危險色 token 背景 + 文字 |
| Callout — Success | 成功色 token 背景 + 文字 |
| Callout — Warning | 警告色 token 背景 + 文字 |
| Form Validation Error | 輸入框邊框以危險色 token 標示；錯誤訊息於下方呈現 |

所有狀態色彩均透過 Token Repository 的 token 取得，確保 light / dark 主題切換時自動適應。

**RESPONSIBILITIES**
- 在所有互動元件上提供一致的 `:focus-visible` 焦點環樣式
- 確保 loading、callout、form validation 狀態在 light / dark 兩主題下均正確呈現
- 焦點環不使用 `outline: none` 移除而不提供替代方案

**INTERACTIONS**
- **消費（Consumes）**：Token Repository（SDS-COMP-001）的狀態色彩 token
- **包含於（Contained in）**：Screen Component Set（SDS-COMP-005）
- **設計依據（References）**：`docs/design/components.html` 定義的元件狀態規格

**TRACE**
- SRS: FR-COMP-001, FR-COMP-002, FR-COMP-003, FR-COMP-004, NFR-A11Y-001

---

## 4. Interaction & Data Flow

#### SDS-FLOW-001

**TITLE**
Application Bootstrap & Theme Initialization

**DESCRIPTION**
應用程式初始化時，主題系統的啟動順序如下（在首次 UI 渲染前完成，以避免主題閃爍）：

```
1. Theme Manager 讀取 Theme Persistence Interface（localStorage）
   ├─ 讀取成功 → 取得值（"light" / "dark" / "system"）
   └─ 讀取失敗 → 使用預設值 "system"（SDS-ERR-001）

2. Theme Manager 根據讀取值設定文件根元素狀態：
   ├─ "light" → 設定 data-theme="light"
   ├─ "dark"  → 設定 data-theme="dark"
   └─ "system" → 移除 / 不設定 data-theme；
                  CSS media query 驅動 dark token（若 OS 為深色）

3. Token Repository 的 CSS 規則依文件根元素狀態即時生效
   → light 或 dark token 已確定，瀏覽器開始渲染

4. Font Loader 確保 DM Sans bundle 可用
   Locale & Direction Manager 設定初始語系的 dir attribute
   Font Loader 按需請求對應語系的 CJK CDN 字型（若適用）

5. Screen Component Set 以已確定的 token 渲染首屏
```

此順序確保使用者首次看到畫面時，token 與方向均已正確設定。

**TRACE**
- SRS: FR-STORE-001, FR-STORE-002, FR-TOGGLE-003, FR-TOKEN-001, FR-TOKEN-002, FR-TOKEN-003

---

#### SDS-FLOW-002

**TITLE**
User-Initiated Theme Switch

**DESCRIPTION**
使用者在 Personal Settings 的 Theme segmented control 選擇新主題後的切換流程：

```
1. Personal Settings 元件捕獲使用者選擇（"light" / "dark" / "system"）
   → 調用 Theme Manager 的主題切換介面

2. Theme Manager 更新文件根元素 data-theme attribute：
   ├─ "light" → data-theme="light"
   ├─ "dark"  → data-theme="dark"
   └─ "system" → 移除 data-theme（CSS media query 接管）

3. CSS 級聯立即生效：Token Repository 的 token 覆寫規則重新計算
   → 所有 var(--color-*) 參考自動採用新 token 值
   → 整個頁面在同一 paint cycle 更新，無 FOIT

4. Theme Manager 將新偏好寫入 Theme Persistence Interface（localStorage）
   ├─ 寫入成功 → 下次初始化時恢復此偏好
   └─ 寫入失敗 → 靜默忽略（本次顯示仍正確，下次重整恢復為 system）
```

**TRACE**
- SRS: FR-TOGGLE-001, FR-TOGGLE-002, FR-STORE-001, FR-DARK-002

---

#### SDS-FLOW-003

**TITLE**
System Theme Change Response

**DESCRIPTION**
當使用者處於 system 模式，且 OS / 瀏覽器的主題偏好發生變更時：

```
1. Theme Manager 在 system 模式下持續監聽 prefers-color-scheme 變更事件

2. 偵測到 OS 主題變更：
   ├─ 若當前模式為 "system" → 文件根元素無 data-theme；
   │   CSS media query (prefers-color-scheme: dark) 自動切換 Token Repository 的 token 集
   │   （純 CSS 驅動，Theme Manager 無需操作 DOM）
   └─ 若當前模式為 "light" 或 "dark" → 忽略 OS 變更；使用者明確選擇優先

3. 整個頁面在 CSS 重新計算後立即呈現新主題
   → 無需重整頁面
```

**TRACE**
- SRS: FR-TOGGLE-003, FR-TOKEN-003

---

#### SDS-FLOW-004

**TITLE**
Locale Change & RTL Activation

**DESCRIPTION**
應用程式語系切換時的 locale 和 RTL 啟動流程：

```
1. 應用程式觸發語系切換（來自語系選擇器或初始語系設定）

2. Locale & Direction Manager 接收新語系：
   ├─ 語系為 "ar" → 設定文件根元素 dir="rtl"
   └─ 其他語系    → 設定文件根元素 dir="ltr"（或保持預設）

3. CSS 邏輯屬性自動根據新 dir 值決定物理方向：
   ├─ LTR：padding-inline-start → padding-left，border-inline-end → border-right
   └─ RTL：padding-inline-start → padding-right，border-inline-end → border-left
   → 所有使用邏輯屬性的元件自動鏡像，無需額外 CSS 規則

4. Locale & Direction Manager 通知 Font Loader 當前語系的字型需求

5. Font Loader 依需求：
   ├─ CJK 語系（zh-tw / zh-cn / ja / ko）→ 請求對應 Noto Sans CDN 字型（SDS-INT-004）
   └─ 其他語系 → DM Sans bundle + 系統 fallback，無 CDN 請求

6. 字型載入完成後，CJK 字元以對應字型呈現（Noto Sans 未載入前以系統字型暫代）
```

**TRACE**
- SRS: FR-RTL-001, FR-RTL-002, FR-LOCALE-001, FR-FONT-002, FR-FONT-003

---

## 5. Interfaces & Adapters

#### SDS-INT-001

**TITLE**
CSS Token Interface

**DESCRIPTION**
CSS Token Interface 是 Token Repository（SDS-COMP-001）對外暴露的 CSS 合約：所有 `var(--token-name)` 引用均指向此介面。

**Light token 介面**（文件根預設）：

| Token 類別 | Token 名稱模式 | 說明 |
| --- | --- | --- |
| 色彩 | `--color-bg`, `--color-nav`, `--color-surface`, `--color-card`, `--color-border`, `--color-border-strong`, `--color-text`, `--color-heading`, `--color-muted`, `--color-muted-2`, `--color-primary`, `--color-primary-strong`, `--color-primary-soft`, `--color-success`, `--color-success-soft`, `--color-danger`, `--color-danger-soft`, `--color-warning`, `--color-warning-soft` | 所有語意色彩值 |
| 間距 | `--space-1` ～ `--space-8` | 4px ～ 32px（0.7× density） |
| 圓角 | `--radius-sm`, `--radius-md`, `--radius-lg` | 6px / 8px / 12px |
| 字型 | `--font-sans` | DM Sans 為首的字型 stack |

**Dark token 覆寫介面**（文件根 dark 狀態）：覆寫所有色彩 token；間距、圓角、字型不變。

**切換機制**：文件根元素的 `data-theme="dark"` attribute 或 `prefers-color-scheme: dark` media query 觸發 dark 覆寫生效。

**TRACE**
- SRS: FR-TOKEN-001, FR-TOKEN-002, FR-TOKEN-003, CON-CSS-001

---

#### SDS-INT-002

**TITLE**
Theme Persistence Interface

**DESCRIPTION**
Theme Persistence Interface 定義主題偏好持久化的鍵值儲存合約，供 Theme Manager（SDS-COMP-002）讀寫。

| 欄位 | 規格 |
| --- | --- |
| Storage type | 瀏覽器客戶端鍵值儲存（頁面載入間持久，同一 origin 可讀） |
| Key | `"theme"` |
| Value | `"light"` \| `"dark"` \| `"system"` |
| Read timing | 應用程式初始化，在首次 UI 渲染前 |
| Write timing | 使用者切換主題後 |
| Read failure behavior | 回傳預設值 `"system"`；不拋出錯誤（SDS-ERR-001） |
| Write failure behavior | 靜默忽略；本次主題顯示不受影響（SDS-ERR-001） |

**TRACE**
- SRS: FR-STORE-001, FR-STORE-002

---

#### SDS-INT-003

**TITLE**
Locale Configuration Interface

**DESCRIPTION**
Locale Configuration Interface 定義語系到排版設定的對應合約，供 Locale & Direction Manager（SDS-COMP-003）消費。

| Locale | Text Direction | CJK Supplemental Font | Arabic / Cyrillic Font |
| --- | --- | --- | --- |
| `en` | `ltr` | — | — |
| `zh-tw` | `ltr` | Noto Sans TC | — |
| `zh-cn` | `ltr` | Noto Sans SC | — |
| `ja` | `ltr` | Noto Sans JP | — |
| `ko` | `ltr` | Noto Sans KR | — |
| `ar` | `rtl` | — | system fallback |
| `es` | `ltr` | — | — |
| `fr` | `ltr` | — | — |
| `ru` | `ltr` | — | system fallback（Cyrillic） |

此介面作為靜態配置資料存在，不依賴外部服務或網路請求。

**TRACE**
- SRS: FR-RTL-001, FR-LOCALE-001, FR-FONT-002, FR-FONT-003

---

#### SDS-INT-004

**TITLE**
Font CDN Interface

**DESCRIPTION**
Font CDN Interface 定義 Font Loader（SDS-COMP-004）請求外部字型資源時的抽象合約。

| 欄位 | 規格 |
| --- | --- |
| Font family | Noto Sans TC / SC / JP / KR |
| Service type | 外部字型服務（stylesheet + font binary） |
| Request trigger | Locale & Direction Manager 通知有 CJK 語系需求時 |
| Response | 瀏覽器接收字型 binary，以對應字型渲染 CJK 字元 |
| CDN failure | Font Loader 靜默降級至系統字型（SDS-ERR-002） |
| CSP prerequisite | 部署環境 CSP 的 `font-src` 必須放行此 CDN 的來源（SDS-OPS-002） |

此介面不定義具體的 URL 或服務商（屬 CAS/CIS 層決策），僅約定「按需 CDN 載入」的行為契約。

**TRACE**
- SRS: FR-FONT-002, NFR-CSP-001

---

## 6. Cross-Cutting Concerns

#### SDS-XCUT-001

**TITLE**
Token Compliance — All Color Values via CSS Custom Properties

**DESCRIPTION**
所有元件的 CSS 色彩值必須透過 CSS Token Interface（SDS-INT-001）的 `var(--color-*)` 取用，不得包含字面色彩值（hex、rgb、hsl）。此規則跨越整個 Screen Component Set（SDS-COMP-005）、Component State Layer（SDS-COMP-006），以及任何包含視覺樣式的 CSS 宣告。

Token 合規性是 light / dark 主題自動切換的基礎前提：Token Repository（SDS-COMP-001）的 token 覆寫機制只對 `var()` 引用生效；字面色彩值不受主題切換影響。

驗證方式：可透過靜態掃描工具檢查是否存在字面色彩值（NFR-MAINT-001）。

**TRACE**
- SRS: NFR-MAINT-001, CON-CSS-001, BA-CONTRACT-001

---

#### SDS-XCUT-002

**TITLE**
Accessibility Focus Ring — Uniform :focus-visible Treatment

**DESCRIPTION**
所有互動元素（按鈕、連結、輸入框、選擇控制項等）必須在獲得鍵盤焦點時呈現一致的焦點環。焦點環設計：使用主色 token（`--color-primary`）作為輪廓色，固定偏移量（2px），僅在鍵盤導覽時顯示（`:focus-visible` 選擇器）。

不允許全域 `outline: none` 移除焦點環而不提供替代視覺回饋。此設計在 light / dark 主題下自動適應（`--color-primary` 在兩主題下均以 token 定義）。

**TRACE**
- SRS: NFR-A11Y-001

---

#### SDS-XCUT-003

**TITLE**
Bidirectional Layout — Logical Properties Across All Components

**DESCRIPTION**
所有元件的水平方向 CSS 屬性（間距、邊框、定位）必須使用 CSS 邏輯屬性變體（`*-inline-*`），而非物理方向屬性（`left/right`）。此規則跨越整個 Screen Component Set（SDS-COMP-005）與 Component State Layer（SDS-COMP-006）。

實施此橫切規則後，RTL layout（`dir="rtl"`）的鏡像行為無需額外撰寫：Locale & Direction Manager（SDS-COMP-003）設定文件根元素的 `dir` 後，CSS 邏輯屬性自動將所有元件的水平方向反轉。

驗證方式：可透過靜態掃描工具確認不存在物理方向屬性（NFR-MAINT-002）。

**TRACE**
- SRS: NFR-MAINT-002, CON-LOGIC-001, FR-RTL-001, FR-RTL-002

---

#### SDS-XCUT-004

**TITLE**
Responsive Layout — Breakpoint System Applied Uniformly

**DESCRIPTION**
Screen Component Set（SDS-COMP-005）中的所有畫面遵循統一的響應式斷點系統：1040px / 820px / 720px / 520px。各斷點的 layout 行為以對應設計頁面的 `@media` 規則為準。

響應式 layout 不得引發水平 body 捲軸；寬度超出容器的內容（如表格、程式碼區塊）在自身容器內提供水平捲動，不撐開頁面。

**TRACE**
- SRS: FR-LIGHT-002

---

## 7. Error Handling Strategy

#### SDS-ERR-001

**TITLE**
localStorage Unavailable — Graceful Degradation to System Theme

**DESCRIPTION**
Theme Manager（SDS-COMP-002）在讀取或寫入 Theme Persistence Interface（SDS-INT-002）時，如果遇到任何例外（儲存不可用、配額超出、安全限制等）：

**讀取失敗策略：**
- 捕獲例外，不向上拋出
- 使用預設主題模式 `"system"` 繼續初始化流程
- 不顯示任何錯誤 UI 或提示訊息
- 應用程式正常渲染，主題跟隨 `prefers-color-scheme`

**寫入失敗策略：**
- 捕獲例外，不向上拋出
- 本次顯示的主題狀態保持正確
- 記錄失敗事件（供監控使用，不面向使用者）
- 下次頁面載入時，持久化未更新，重新降級為 `"system"`

此策略確保私密瀏覽模式或瀏覽器限制環境下的使用者獲得可用體驗。

**TRACE**
- SRS: FR-STORE-002

---

#### SDS-ERR-002

**TITLE**
Font CDN Request Failure — System Font Fallback

**DESCRIPTION**
Font Loader（SDS-COMP-004）向 Font CDN Interface（SDS-INT-004）請求 Noto Sans 系列字型時，如果 CDN 請求失敗（網路不可達、CDN 服務中斷、CSP 阻擋等）：

**降級策略：**
- 瀏覽器字型 stack（`--font-sans` token）在 Noto Sans 字型缺席時，自動 fallback 至系統通用字型（`system-ui`）
- 系統通用字型可能無法正確呈現 CJK 字元（以系統預裝字型替代），但文字不會消失（tofu 方塊在系統有任何 CJK 字型時不會發生）
- Font Loader 不重試 CDN 請求（避免頁面渲染被阻塞）
- 不向使用者顯示字型載入錯誤訊息

DM Sans（本機 bundle）不受 CDN 故障影響，主要 UI 字型始終可用。

**TRACE**
- SRS: FR-FONT-002, FR-FONT-003

---

## 8. Deployment & Operational Design

#### SDS-OPS-001

**TITLE**
DM Sans Bundle Included in Frontend Build Assets

**DESCRIPTION**
DM Sans 字型檔必須作為前端應用程式 build 資產的一部分，與 HTML / CSS / JavaScript 等靜態資源一同由同一 origin 提供服務。

**設計要求：**
- DM Sans 字型資源在 build 過程中納入資產集合
- 字型請求不依賴外部 CDN（確保 NFR-PERF-001：無 FOUT）
- 字型在應用程式資源可達時即可用，不受第三方服務狀態影響
- 字型 binary 格式由 CAS 確定，應以現代瀏覽器最佳相容性為選取依據

**TRACE**
- SRS: FR-FONT-001, NFR-PERF-001

---

#### SDS-OPS-002

**TITLE**
CSP font-src Configuration for Google Fonts

**DESCRIPTION**
應用程式的 Content Security Policy（CSP）必須在 `font-src` 指令中放行 Noto Sans CDN 字型來源的兩個端點（stylesheet origin 和 font binary origin）。

**設計要求：**
- CSP 設定在部署層（HTTP response header 或 meta tag）完成
- `font-src` 放行 stylesheet 請求端點與字型 binary 端點
- 放行範圍最小化（僅允許字型載入所需，不做通配）
- 未放行時，瀏覽器會靜默阻擋 CDN 請求，觸發 SDS-ERR-002 字型 fallback

此設計項目的具體 domain 名稱（`fonts.googleapis.com`、`fonts.gstatic.com`）屬 CAS 層的具體技術約束，由 CAS 規格記錄。

**TRACE**
- SRS: NFR-CSP-001

---

## Appendix A. Traceability Policy (Informative)

本 SDS 的每個設計項目（SDS-DES-*、SDS-COMP-*、SDS-FLOW-*、SDS-INT-*、SDS-XCUT-*、SDS-ERR-*、SDS-OPS-*）均在 TRACE 欄位中引用至少一個 SRS trace ID（FR-*、NFR-*、CON-*、BA-*）。

下游規格（CAS / CIS / CSS / STS）引用 SDS trace ID 時，可透過 TRACE 欄位向上追溯至 SRS 需求；SRS 需求可向上追溯至 Objective o01。

| SDS Trace Prefix | SRS Trace Coverage |
| --- | --- |
| SDS-DES-001～004 | FR-TOKEN-*, FR-DARK-002, FR-TOGGLE-002/003, FR-TOKEN-003, FR-RTL-001/002, CON-LOGIC-001, FR-FONT-*, NFR-MAINT-002, NFR-PERF-001 |
| SDS-COMP-001～006 | FR-TOKEN-001/002/003, CON-CSS-001, FR-TOGGLE-001/002/003, FR-STORE-001/002, FR-DARK-002, FR-RTL-001, FR-LOCALE-001, FR-FONT-001/002/003, NFR-PERF-001, NFR-CSP-001, FR-LIGHT-001/002, FR-DARK-001, CON-DESIGN-001, CON-FRAME-001, BA-CONTRACT-001, FR-COMP-001/002/003/004, NFR-A11Y-001 |
| SDS-FLOW-001～004 | FR-STORE-001/002, FR-TOGGLE-003, FR-TOKEN-001/002/003, FR-TOGGLE-001/002, FR-DARK-002, FR-RTL-001/002, FR-LOCALE-001, FR-FONT-002/003 |
| SDS-INT-001～004 | FR-TOKEN-001/002/003, CON-CSS-001, FR-STORE-001/002, FR-RTL-001, FR-LOCALE-001, FR-FONT-002/003, NFR-CSP-001 |
| SDS-XCUT-001～004 | NFR-MAINT-001/002, CON-CSS-001, BA-CONTRACT-001, NFR-A11Y-001, CON-LOGIC-001, FR-RTL-001/002, FR-LIGHT-002 |
| SDS-ERR-001～002 | FR-STORE-002, FR-FONT-002/003 |
| SDS-OPS-001～002 | FR-FONT-001, NFR-PERF-001, NFR-CSP-001 |

---

## Appendix B. Authoring and Structural Constraints (Informative)

- Section hierarchy and numbering are fixed per SDS template.
- All design items MUST declare an ID in format `SDS-{CATEGORY}-{SEQ}`.
- TRACE field must cite at least one valid SRS trace ID.
- Free-form narrative outside defined fields is not allowed.
- This SDS must not contain programming language syntax, framework API names, file paths, or code structure (delegate to CAS / CIS / CSS).

---

## Appendix C. Notes

1. **App.html（Design Index）**：`docs/design/App.html` 是設計規格導覽頁，不對應 SPA 產品路由。SDS-COMP-005 中的 Screen Component Set 包含此項以完整覆蓋設計 Boundary，但 task 規劃時需確認是否需要對應的前端 Index 頁面（o01 Open Q 遺留項）。

2. **CSS 架構待定**：現有 `frontend/src/` 的 CSS 組織方式（CSS Modules / global / 混用）在 SDS 設計時尚未確認（o01 Open Q2）。本 SDS 的設計原則在任何 CSS 組織方式下均適用；具體實作方案由 CIS / CSS 規格定義。

3. **Gap Analysis 待執行**：現行前端實作與設計規格的差異範圍（o01 Open Q1）將在 task 規劃時透過 gap analysis 確認，不影響本 SDS 的設計有效性。
