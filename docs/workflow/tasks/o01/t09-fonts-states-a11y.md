---
meta:
  type: task
  id: "o01-t09-fonts-states-a11y"
  title: "多語字型 + 元件狀態 + a11y — 9 locales + hover/focus/disabled + keyboard"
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
  execution_boundary: "docs/workflow/boundaries/o01-t09-fonts-states-a11y.md"
  evidence: "docs/workflow/evidence/o01-t09-fonts-states-a11y.md"
  primary: "docs/design/components.html"
  related:
    - "docs/workflow/tasks/o01/t04-locale-font-loader.md"
    - "docs/workflow/tasks/o01/t05-bootstrap-csp.md"
    - "docs/workflow/tasks/o01/t06-light-theme-conformance.md"
    - "docs/workflow/tasks/o01/t07-dark-theme-conformance.md"
relations:
  depends_on:
    - "docs/workflow/tasks/o01/t04-locale-font-loader.md"
    - "docs/workflow/tasks/o01/t05-bootstrap-csp.md"
    - "docs/workflow/tasks/o01/t06-light-theme-conformance.md"
    - "docs/workflow/tasks/o01/t07-dark-theme-conformance.md"
  supersedes: []
  superseded_by: null
---

# Task: 多語字型 + 元件狀態 + a11y — 9 locales + hover/focus/disabled + keyboard

> This is an Implementation Task. Its Execution Task Boundary is at
> `docs/workflow/boundaries/o01-t09-fonts-states-a11y.md`.

---

## 1. Purpose

完成 o01 的最後兩個驗收層：（1）9 語系字型正確性——en 使用 DM Sans self-hosted bundle，zh-TW/zh-CN/ja/ko 觸發對應 Noto Sans CJK CDN 請求（非重複），ar 使用系統字型 fallback（無 404），es/fr/ru 拉丁/Cyrillic 正確顯示，9 語系在 light + dark 下無缺字（tofu）；（2）元件互動狀態與鍵盤可及性——所有互動元件的 hover/active/disabled/`:focus-visible` 視覺狀態符合 `docs/design/components.html`，skeleton/spinner/callout 狀態正確，Tab 鍵導覽顯示焦點環（`outline: 2px solid var(--color-primary); outline-offset: 2px`），light + dark 兩主題下均正確。

---

## 2. Boundary

### In Scope

**字型（STS-TC-E2E-013）：**
* en：DM Sans self-hosted（無 Google Fonts DM Sans 請求）
* zh-TW → Noto Sans TC CDN（一次）；zh-CN → Noto Sans SC；ja → Noto Sans JP；ko → Noto Sans KR
* ar：系統字型 fallback（無字型 CDN 請求，無 404）
* es/fr/ru：拉丁/Cyrillic 字元正確顯示
* 9 語系 × light + dark → 無缺字（tofu 方塊）
* CSP console 無字型阻擋錯誤；Noto Sans CDN 請求回應 200

**元件狀態 + a11y（STS-TC-E2E-014）：**
* hover：按鈕/連結/控制項背景色符合 `docs/design/components.html`
* active/pressed：視覺反饋符合設計規格
* disabled：opacity 降低或 muted 色彩，游標 `not-allowed`
* `:focus-visible`：`outline: 2px solid var(--color-primary); outline-offset: 2px`（light: `#4a6fa5`、dark: `#9184d9`）
* skeleton：動畫色彩使用 design token；spinner：尺寸與動畫符合規格
* error callout：`--color-danger`；success：`--color-success`；warning：`--color-warning`
* 表單驗證錯誤：輸入框邊框 `--color-danger`，錯誤訊息於下方
* Tab 鍵導覽：所有互動元素顯示焦點環（不得有 `outline: none` 無替代）
* light + dark 兩主題下所有狀態均正確

### Out of Scope

* 其他語系（zh-TW/zh-CN/ja/ko/ar）的 layout 視覺合規（非 ar locale 無 RTL 差異；ar 屬 t08）
* 業務功能的 UX 流程 — 屬既有 o00 任務範圍
* 視覺狀態以外的無障礙需求（screen reader、ARIA、color contrast ratio 計算）

---

## 3. Must / Must Not

### Must

* DM Sans 從 same-origin bundle 載入，不向 Google Fonts 發 DM Sans 請求（CAS-FE-CON-005）
* 每個 CJK locale 的 Noto Sans CDN 請求出現且僅出現一次（冪等，t04 保證）
* ar 語系：無字型 CDN 404，阿拉伯文字元以系統字型正確顯示
* 9 語系 × 2 主題：無 tofu 方塊（字型降級但不空格）
* `:focus-visible` 焦點環：`outline: 2px solid var(--color-primary); outline-offset: 2px`（CON-DESIGN-001）
* 無互動元素全域使用 `outline: none` 且未提供 `:focus-visible` 替代（CAS-FE-CON-007）
* `npm run lint:colors` 零 match，`npm run lint:rtl` 零 match

### Must Not

* 使用 `outline: 0` 或 `outline: none` 抑制焦點環而不提供可見替代
* 在 hover/active/focus 樣式中引入 hex/rgb 色彩（使用 token）
* 修改 `docs/design/components.html` 設計頁面

---

## 4. Inputs

| Artifact                          | Source                                |
| --------------------------------- | ------------------------------------- |
| LocaleManager + FontLoader（t04） | `src/frontend/src/shared/`            |
| Bootstrap + CSP（t05）            | SPA 啟動序列                          |
| Light 合規元件 CSS（t06）         | `src/frontend/src/` 各元件            |
| Dark 合規元件 CSS（t07）          | `src/frontend/src/` 各元件            |
| 元件狀態設計參考                  | `docs/design/components.html`（唯讀） |

---

## 5. Outputs

| Artifact                                                  | Path                                                    |
| --------------------------------------------------------- | ------------------------------------------------------- |
| 元件狀態 CSS（hover/focus/disabled/loading/callout 補充） | `src/frontend/src/` 各元件目錄                          |
| Execution Task Boundary                                   | `docs/workflow/boundaries/o01-t09-fonts-states-a11y.md` |
| Evidence                                                  | `docs/workflow/evidence/o01-t09-fonts-states-a11y.md`   |

---

## 6. Acceptance Criteria

**字型（STS-TC-E2E-013）：**
* [x] en：DM Sans 以 self-hosted 方式載入（DevTools Network → 無 fonts.googleapis.com/css?family=DM+Sans 請求）
* [x] zh-TW → Noto Sans TC CDN 請求出現（回應 200，僅一次）；zh-CN/ja/ko 類推
* [x] ar：無 CDN 字型 404，阿拉伯文正確顯示
* [x] 9 語系 × light + dark：目視無缺字（tofu）
* [x] DevTools Console：無 CSP 字型阻擋錯誤

**元件狀態 + a11y（STS-TC-E2E-014）：**
* [x] Hover 狀態：按鈕背景色符合 `docs/design/components.html`（使用 `--color-primary-hover` 或等效 token）
* [x] Active/pressed：視覺反饋符合設計
* [x] Disabled：opacity 降低，游標 `not-allowed`
* [x] `:focus-visible`：2px solid `--color-primary`，offset 2px（Tab 鍵可觸發，light: `#4a6fa5`、dark: `#9184d9`）
* [x] Skeleton：animation + token 色彩；Spinner：尺寸符合規格
* [x] Error callout `--color-danger`；Success `--color-success`；Warning `--color-warning`
* [x] 表單驗證錯誤：輸入框邊框 `--color-danger`，錯誤訊息顯示
* [x] Tab 鍵導覽所有互動元素均有可見焦點環
* [x] Light + dark 兩主題下所有狀態均正確

---

## 7. Test Plan

```bash
# PR-blocking grep
npm run lint:colors && npm run lint:rtl

# 字型手動驗證（STS-TC-E2E-013）：
# 1. 切換語系，DevTools Network 過濾 fonts.googleapis.com
# 2. zh-TW → 確認 Noto+Sans+TC 請求 200
# 3. 重複切換至 zh-TW → 不再發第二次請求
# 4. ar → 確認無字型 CDN 請求，阿拉伯文字元顯示正常
# 5. en → 確認無 DM+Sans CDN 請求（僅 /assets/DM-Sans-*.woff2 same-origin）
# 6. 各語系切換至 dark theme，目視確認無 tofu

# 元件狀態手動驗證（STS-TC-E2E-014）：
# 1. 前往 docs/design/components.html 查看設計規格
# 2. SPA 中對照觸發：hover、click (active)、disabled attribute
# 3. Tab 鍵導覽：每個 focusable 元素顯示 2px solid 焦點環
# 4. DevTools Accessibility 面板：確認無 outline:none 遺漏
# 5. 在 dark theme 下重複所有狀態驗證
# 6. 觸發 skeleton（loading state）、error callout、success callout、warning callout
# 7. 表單提交空白欄位 → 確認錯誤邊框 + 錯誤訊息

# Accessibility automated scan（optional：若 t09 前已有 a11y CI）：
npm run test:a11y
```

---

## 8. Notes

- 焦點環規格（`outline: 2px solid var(--color-primary); outline-offset: 2px`）來自 o01 objective §4 Constraints；若現行元件使用 `box-shadow` 實作焦點環，需統一遷移至 `outline`（或確認設計頁面以 `box-shadow` 為準）。
- ar 語系的系統字型 fallback 需要 font-stack 設定（`font-family: 'DM Sans', 'Noto Sans Arabic', system-ui, sans-serif` 或等效）；本任務確認 ar 語系的 Arabic 字元以系統字型正確 fallback。
- 9 語系的 no-tofu 驗證需要每個語系都有足夠的測試文字（含目標語系字元），若 SPA 有 i18n 翻譯已完成則此測試直接可用。
- t09 是 o01 的最後任務；完成後請更新 `.adc/status.md` 並準備 o01 acceptance report。
