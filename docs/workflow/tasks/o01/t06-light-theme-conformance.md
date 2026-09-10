---
meta:
  type: task
  id: "o01-t06-light-theme-conformance"
  title: "Light Theme 16 畫面視覺合規 — 1280px + 4 響應式斷點"
  track: "requirement"
  status: "completed"
  complexity: "L"
  estimated_duration: "3–5 days"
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
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  execution_boundary: "docs/workflow/boundaries/o01-t06-light-theme-conformance.md"
  evidence: "docs/workflow/evidence/o01-t06-light-theme-conformance.md"
  primary: "docs/design/App.html"
  related:
    - "docs/design/login.html"
    - "docs/design/issue_trace_chat.html"
    - "docs/design/file_list.html"
    - "docs/design/file_upload.html"
    - "docs/design/chat_history.html"
    - "docs/design/feedback_history.html"
    - "docs/design/user_management.html"
    - "docs/design/audit_log.html"
    - "docs/design/smtp_settings.html"
    - "docs/design/llm_settings.html"
    - "docs/design/personal_settings.html"
    - "docs/design/components.html"
    - "docs/design/logout_confirmation.html"
    - "docs/design/account_locked.html"
    - "docs/design/forbidden.html"
    - "docs/workflow/tasks/o01/t02-token-repository.md"
    - "docs/workflow/tasks/o01/t05-bootstrap-csp.md"
relations:
  depends_on:
    - "docs/workflow/tasks/o01/t02-token-repository.md"
    - "docs/workflow/tasks/o01/t05-bootstrap-csp.md"
  supersedes: []
  superseded_by: null
---

# Task: Light Theme 16 畫面視覺合規 — 1280px + 4 響應式斷點

> This is an Implementation Task. Its Execution Task Boundary is at
> `docs/workflow/boundaries/o01-t06-light-theme-conformance.md`.

---

## 1. Purpose

使所有 16 個 SPA 畫面在 light theme 下，視覺呈現與 `docs/design/*.html` 設計契約目視一致。包含 1280px 桌面視圖（色彩、字型、間距、元件外觀）與四個響應式斷點（1040/820/720/520px）的 layout 符合設計的 `@media` 規則，以及 `body` 無水平捲軸、寬內容在容器內捲動。`docs/design/` 為唯讀，所有元件 CSS 均使用 `var(--color-*)` token，無硬編碼色彩，無物理方向屬性。

---

## 2. Boundary

### In Scope

以下 16 個畫面在 light theme 下對齊對應 `docs/design/*.html`：

| 畫面                | 設計規格                               |
| ------------------- | -------------------------------------- |
| Design Index        | `docs/design/App.html`                 |
| Login               | `docs/design/login.html`               |
| Logout Confirmation | `docs/design/logout_confirmation.html` |
| Account Locked      | `docs/design/account_locked.html`      |
| Forbidden           | `docs/design/forbidden.html`           |
| Issue Trace Chat    | `docs/design/issue_trace_chat.html`    |
| File List           | `docs/design/file_list.html`           |
| File Upload         | `docs/design/file_upload.html`         |
| Chat History        | `docs/design/chat_history.html`        |
| Feedback History    | `docs/design/feedback_history.html`    |
| User Management     | `docs/design/user_management.html`     |
| Audit Log           | `docs/design/audit_log.html`           |
| SMTP Settings       | `docs/design/smtp_settings.html`       |
| LLM Settings        | `docs/design/llm_settings.html`        |
| Personal Settings   | `docs/design/personal_settings.html`   |
| UI Components       | `docs/design/components.html`          |

涵蓋：1280px 桌面視覺合規 + 4 個響應式斷點（1040/820/720/520px）。

### Out of Scope

* Dark theme 視覺合規 — 屬 t07
* ar RTL layout — 屬 t08
* 多語字型 CJK — 屬 t09
* 元件 hover/focus/disabled 詳細狀態 — 屬 t09（共享）
* `docs/design/` 設計檔案的任何修改

---

## 3. Must / Must Not

### Must

* 所有元件 CSS 使用 `var(--color-*)` 引用色彩（CON-CSS-001）
* 所有水平間距使用 CSS 邏輯屬性（CON-LOGIC-001）
* `grep -rE "#[0-9a-fA-F]{3,8}|rgba?\(|hsla?\(" frontend/src/` → 零 match（CAS-FE-ASSURE-001）
* `grep -rE "\b(padding|margin|border)-(left|right)\s*:" frontend/src/` → 零 match（CAS-FE-ASSURE-001）
* 16 個畫面在 1280px 下與 `docs/design/*.html` 目視一致（色彩、字型 DM Sans 14px、間距 0.7× density）
* body 無水平捲軸；table 等寬內容在容器內捲動

### Must Not

* 修改 `docs/design/` 中任何設計檔案
* 在元件 CSS 中引入任何 hex/rgb/hsl 值
* 自行發明不在設計規格中的視覺狀態
* 使用 `padding-left/right`、`margin-left/right`、`border-left/right`

---

## 4. Inputs

| Artifact                          | Source                                 |
| --------------------------------- | -------------------------------------- |
| 16 個 docs/design/*.html 設計頁面 | `docs/design/`（唯讀）                 |
| Token Repository CSS（t02）       | `src/frontend/src/shared/styles/`      |
| Bootstrap 統合（t05）             | SPA 啟動序列                           |
| Gap Analysis（t01 決定的架構）    | `docs/reports/gap/o01-gap-analysis.md` |

---

## 5. Outputs

| Artifact                | Path                                                          |
| ----------------------- | ------------------------------------------------------------- |
| 更新的元件 CSS 檔案     | `src/frontend/src/` 各元件目錄                                |
| Execution Task Boundary | `docs/workflow/boundaries/o01-t06-light-theme-conformance.md` |
| Evidence                | `docs/workflow/evidence/o01-t06-light-theme-conformance.md`   |

---

## 6. Acceptance Criteria

* [x] 16 個畫面在 1280px light theme 下與 `docs/design/*.html` 目視一致（色彩、字型、間距、元件外觀）（STS-TC-E2E-010）
* [x] 在 1040/820/720/520px 各斷點 layout 符合設計 `@media` 規則（STS-TC-E2E-010）
* [x] body 無水平捲軸；table/程式碼等寬內容在容器內捲動（STS-TC-E2E-010）
* [x] `npm run lint:colors` 零 match（STS-TC-INT-014）
* [x] `npm run lint:rtl` 零 match（STS-TC-INT-015）
* [x] `html { font-size: 14px }`；DM Sans 為主要字型（o01 §4 Constraints）

---

## 7. Test Plan

```bash
# PR-blocking grep（由 t02 建立）
npm run lint:colors && npm run lint:rtl

# 視覺合規手動驗證（16 畫面 × 5 viewport）：
# 對每個畫面（16 個），在瀏覽器：
# 1. 設定 viewport 為 1280px（DevTools）
# 2. 對照 docs/design/{screen}.html 目視確認色彩、字型、間距
# 3. 調整至 1040px → 確認 layout 符合設計 @media 規則
# 4. 調整至 820px、720px、520px 各重複一次
# 5. 確認 body 無水平捲軸
# 6. 確認 table/wide content 在自身容器內捲動
# （可使用 Playwright 截圖輔助比對，工具由 sts-b02 §7 Q1 人工決定）
```

---

## 8. Notes

- 此任務是 o01 中工作量最大的任務（複雜度 L），需依 gap analysis（t01）的差異清單逐畫面處理。
- 元件 CSS 的遷移策略（全局 CSS 替換 vs. CSS Modules token 引用）由 t01 CSS 架構決策決定。
- 若某些 CSS 已使用 token，需確認 token 值與 docs/design/ 的具體 hex 值完全一致（可能存在舊 token 值不符的情況）。
- 視覺比對工具（Playwright vs 人工）屬 sts-b02 §7 Q1 人工決策，不阻擋本任務；本任務使用人工目視比對 + 截圖記錄。
- 16 個畫面建議分批處理：Auth（4）→ Core App（3）→ File（2）→ Chat/Feedback（2）→ Admin（3）→ Settings（2）
