---
meta:
  type: interview
  id: "i05-i01-frontend-style-conformance"
  title: "Intent Interview — i01 Frontend Style Conformance"
  category: "interview-intent"
  target: "intent"
  requirements_baseline: "not_applicable"
  track: "requirement"
  status: "clarified"
  source: "i01-frontend-style-conformance + user confirmation"
  author: human user
  generate: AI Model
  created: "2026-09-09"
  updated: "2026-09-09"
  owner_role: "requirements-facilitator"
refs:
  target: "docs/formulation/intents/i01-frontend-style-conformance.md"
  boundary: null
  primary: "docs/formulation/goals/g01-frontend-style-conformance.md"
  related:
    - "docs/design/App.html"
    - "docs/design/dark/_dark.css"
    - "docs/design/components.html"
    - "docs/design/ar/login.html"
relations:
  supersedes: []
  superseded_by: null
---

# Interview: Intent Interview — i01 Frontend Style Conformance

---

## 1. 本次面談目標

釐清 i01 的三個 Intent 邊界問題，以確認 Objective 範圍：

1. Dark theme 是否與 Light theme 同一 Objective 交付？
2. RTL（`ar` 語系）實作深度為何？
3. 16 畫面的對齊工作是否在單一 Objective 內完成？

---

## 2. 面談前已確認的上下文

**Intent：** i01-frontend-style-conformance（status: confirmed）
**Goal：** g01-frontend-style-conformance（status: confirmed）
**設計契約：** `docs/design/*.html`（16 畫面 × light + dark × 9 語系）

從 i01 Known Constraints 已確認：
- 設計檔案為唯讀規格契約；前端向設計對齊，不修改設計
- CSS 自定義屬性 token 機制，不硬編碼 hex 值
- RTL：`ar` 語系需套用 `dir="rtl"` + 邏輯屬性
- 字型：DM Sans + Noto Sans 家族

---

## 3. 問題與回答

### Q1：Dark theme 與 Light theme 是同一個 Objective 完成，還是分兩期？

**問題：** 本次前端樣式對齊，Dark theme（Nocturne 設計系統）是要與 Light theme 同一個 Objective 一起交付，還是先完成 Light，Dark theme 作為後續獨立 Objective？

**Recommendation：** (A) 同一 Objective

**Rationale：** `docs/design/dark/` 已完整存在，`_dark.css` 架構明確；分兩期會導致 theme toggle 上線但 Dark 無效，需額外 UI 保護邏輯。

**回答：** A — 同一個 Objective（o01）同步交付 light + dark 兩套主題

**回答者：** user

**狀態：** answered

---

### Q2：RTL 實作深度 — 完整雙向 Layout 或僅文字方向？

**問題：** `ar` 語系的 RTL 對齊目標是：
- (A) 完整 RTL Layout：邏輯屬性、側邊欄 / 表格 / icon 鏡像翻轉，符合 `docs/design/ar/`
- (B) 僅文字方向：套用 `dir="rtl"`，不做精確 layout 鏡像

**Recommendation：** (A) 完整 RTL Layout

**Rationale：** `docs/design/ar/` 已有完整 RTL 設計，選 (B) 會違反「以設計檔案為準」的確認決定。

**回答：** A — 完整 RTL Layout，符合 `docs/design/ar/` 各頁面呈現

**回答者：** user

**狀態：** answered

---

### Q3：Style 對齊是單一 Objective 完成，還是逐畫面分多個 Objective？

**問題：** 16 畫面的樣式對齊工作是：
- (A) 單一 Objective（o01），內部拆 task（t01 = token/DS foundation，t02–tNN = 逐畫面或功能群組）
- (B) 多個 Objective，各自有獨立 boundary

**Recommendation：** (A) 單一 Objective

**Rationale：** 各畫面有共同 token 依賴，分 Objective 會導致 boundary 難以維持；intent 的「一對一」原則更適合此規模。

**回答：** A — 單一 Objective（o01），內部以 task 拆分

**回答者：** user

**狀態：** answered

---

## 4. 確認事實

以下為本次面談後的完整確認事實清單：

### 4.1 設計契約

- `docs/design/*.html` 為 UI 設計契約的唯一來源（唯讀）
- Light theme：16 個畫面，各頁面 inline `<style>` 為 token 基準
- Dark theme：`docs/design/dark/_dark.css`（Nocturne DS）為單一 token 來源，16 個畫面對應
- 多語系：9 個語系（en / zh-tw / zh-cn / ja / ko / ar / es / fr / ru），含 RTL（ar）
- 設計畫面類型：Auth（4）、App（5）、Admin（4）、User（1）、Reference（1）、Index（1）= 16 畫面

### 4.2 交付範圍（Objective o01）

- Light + Dark 雙主題同一 Objective 一起交付（Q1: A）
- RTL 為完整雙向 Layout，符合 `docs/design/ar/` 各頁面（Q2: A）
- 單一 Objective o01，內部以 task 拆分（Q3: A）
- 估計 task 結構：token/DS foundation → auth 頁面 → app 頁面 → admin 頁面 → user 設定 → i18n/RTL → 整合驗收

### 4.3 技術方向（已確認，細節屬 task 層級）

- CSS 自定義屬性（`--color-*`、`--space-*`、`--radius-*`）；不硬編碼 hex 值
- `data-theme` attribute 控制主題切換；system 選項跟隨 `prefers-color-scheme`
- `dir="rtl"` + 邏輯屬性（`padding-inline-*`、`border-inline-*`）
- 字型：DM Sans + Noto Sans TC / SC / JP / KR + 系統字型（阿拉伯、Cyrillic）
- `:focus-visible` 統一焦點環樣式

### 4.4 排除範圍（不在 o01 內）

- 後端 API 契約、資料 schema、業務邏輯
- 新功能需求
- 第三方 UI library 選型決策
- 動態資料整合 / API mock
- 設計檔案本身的修改

---

## 5. 剩餘未知項（已降級至 task 層級，不阻擋 Objective 生成）

以下項目不影響 Intent 或 Objective 邊界定義，屬 task / 執行層級的發現工作：

| # | 未知項 | 處理層級 |
|---|---|---|
| 1 | Gap 規模：現行前端與設計的樣式差異程度 | task（執行前 gap analysis） |
| 2 | 現有 CSS 架構：CSS Modules / global stylesheet / Tailwind / 混用 | task（`frontend/src/` 檢查） |
| 3 | 字型載入方式：Google Fonts CDN 或本機 bundle | task（CSP 與離線需求確認） |
| 4 | 主題切換機制：React context / localStorage / URL param | task（實作設計） |
| 5 | 測試策略：目視 review 或 visual regression（Playwright） | STS 層級 |

---

## 6. 面談結果

**Result：** ready_for_objective

本次面談完整解決了三個影響 Intent 邊界的問題：

- **交付範圍**：light + dark 雙主題 + 完整 RTL + 9 語系，同一 Objective（o01）內完成
- **Objective 結構**：單一 o01，內部以 task 拆分（token foundation → 逐功能群組畫面 → i18n/RTL → 驗收）
- **設計契約**：`docs/design/*.html` 為唯讀規格，任何衝突以設計為準

**下一步：** `/adc-generate objective i01`

---

## 7. 備註

- 面談於 2026-09-09 進行，三題皆由使用者直接確認
- i01 intent 已為 `confirmed` 狀態；本 interview record 補充邊界釐清，不修改 intent 內容
- Objective 生成時需更新 i01 的 `refs.objective` 為 o01 路徑
