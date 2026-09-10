---
meta:
  type: interview
  id: "i06-o01-frontend-style-conformance"
  title: "Objective Interview — o01 Frontend Style Conformance（技術約束補充）"
  category: "interview-objective"
  target: "objective"
  requirements_baseline: "not_applicable"
  track: "requirement"
  status: "clarified"
  source: "o01-frontend-style-conformance open questions 3 & 4 + user confirmation"
  author: human user
  generate: AI Model
  created: "2026-09-09"
  updated: "2026-09-09"
  owner_role: "product-manager"
refs:
  target: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  boundary: null
  primary: "docs/formulation/intents/i01-frontend-style-conformance.md"
  related:
    - "docs/formulation/goals/g01-frontend-style-conformance.md"
    - "docs/workflow/interviews/i05-i01-frontend-style-conformance.md"
relations:
  supersedes: []
  superseded_by: null
---

# Interview: Objective Interview — o01 Frontend Style Conformance（技術約束補充）

---

## 1. 本次面談目標

解決 o01 Open Questions 中的兩個人工決策項，使 SRS 生成時的技術約束欄位完整：

- **Open Q3**：字型載入方式（Google Fonts CDN / 本機 bundle / 混用）
- **Open Q4**：主題切換持久化機制（localStorage / 後端 / URL param / 僅 Context）

---

## 2. 面談前已確認的上下文

**Objective：** o01-frontend-style-conformance（status: confirmed）
**上游鏈：** g01（confirmed）→ i01（confirmed）→ i05 interview（clarified）→ o01（confirmed）

從 o01 已確認：
- 字型需求：DM Sans + Noto Sans TC / SC / JP / KR + 系統字型（阿拉伯、Cyrillic）
- 主題切換：Personal Settings → Light / Dark / System 三選項
- Success Criteria §5.6：主題選擇在頁面重整後保持不變
- Out of Scope：後端 API 變更（即主題持久化不可依賴後端）

---

## 3. 問題與回答

### Q1：字型載入方式

**問題：** DM Sans 與 Noto Sans 家族的載入方式為何？
- (A) Google Fonts CDN
- (B) 本機 bundle（Self-hosted）
- **(C) 混用：DM Sans 本機 bundle，Noto Sans 系列從 CDN 載入**

**Recommendation：** (C) — DM Sans bundle 確保主字型無 FOUT；Noto Sans 體積龐大，CDN 載入利用瀏覽器快取。

**回答：** C — 混用策略：DM Sans 本機 bundle，Noto Sans 系列（TC / SC / JP / KR）從 Google Fonts CDN 載入

**回答者：** user

**狀態：** answered

---

### Q2：主題切換持久化機制

**問題：** 使用者在 Personal Settings 選擇主題後，偏好如何跨頁面保持？
- **(A) localStorage**：`theme: "light" | "dark" | "system"`，頁面載入時讀取
- (B) 後端 / User Profile
- (C) URL param
- (D) 僅 React Context（非持久化）

**Recommendation：** (A) — 純前端實現，無後端依賴，符合 o01 Out of Scope 約束。

**回答：** A — localStorage 儲存主題偏好（key: `theme`，值: `"light" | "dark" | "system"`）

**回答者：** user

**狀態：** answered

---

## 4. 確認事實

本次面談新增以下已確認技術約束（補充至 o01 與 SRS）：

### 4.1 字型載入策略（混用）

| 字型 | 載入方式 | 說明 |
|---|---|---|
| DM Sans | 本機 bundle（self-hosted） | 主 UI 字型；bundle 確保無 FOUT，約 50–80 KB |
| Noto Sans TC | Google Fonts CDN | 繁體中文補足字型 |
| Noto Sans SC | Google Fonts CDN | 簡體中文補足字型 |
| Noto Sans JP | Google Fonts CDN | 日文補足字型 |
| Noto Sans KR | Google Fonts CDN | 韓文補足字型 |
| 阿拉伯文 / Cyrillic | 系統字型 fallback | 不額外載入 |

**CSP 影響：** `font-src` 需放行 `fonts.googleapis.com` 與 `fonts.gstatic.com`。

### 4.2 主題切換持久化

- 儲存位置：`localStorage`
- Key：`theme`
- 值域：`"light" | "dark" | "system"`
- 行為：頁面載入時讀取 localStorage 值，套用對應的 `data-theme` attribute 至 `<html>` 元素；讀取失敗（localStorage 被清除或不可用）則預設 `"system"`
- `"system"` 選項：跟隨 `prefers-color-scheme` media query，不寫入固定主題值

---

## 5. 剩餘未知項

以下 3 項維持於 o01 Open Questions，不阻擋 SRS 生成：

| # | 未知項 | 狀態 | 處理層級 |
|---|---|---|---|
| 1 | Gap 規模：現行前端樣式差異程度 | open（AI 執行 gap analysis） | task 開始前 |
| 2 | 現有 CSS 架構：CSS Modules / Tailwind / global | open（AI 檢查 `frontend/src/`） | t01 task |
| 5 | Visual regression testing：是否引入 Playwright | open（human 決定） | STS 規格時 |

---

## 6. 面談結果

**Result：** ready_for_spec

兩個人工決策項已全部確認：

| 技術約束 | 確認值 |
|---|---|
| 字型載入 | DM Sans 本機 bundle；Noto Sans 系列 Google Fonts CDN；系統字型 fallback（阿拉伯、Cyrillic） |
| 主題持久化 | `localStorage` key `theme`，值 `"light" \| "dark" \| "system"`；讀取失敗預設 `"system"` |

**o01 Open Questions 更新：**
- Open Q3（字型載入）→ `resolved`
- Open Q4（主題切換機制）→ `resolved`

**下一步：** `/adc-generate srs`

---

## 7. 備註

- 本次面談係補充 o01 技術約束；不修改 o01 的 Scope 或 Success Criteria 內容
- CSP 放行（`fonts.googleapis.com`、`fonts.gstatic.com`）應於 CAS 規格中記錄
- localStorage 不可用情境（私密瀏覽、瀏覽器限制）需在 SRS 或 SDS 的邊緣情境中處理
