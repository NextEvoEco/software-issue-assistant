---
meta:
  type: boundary
  id: "o01-t06-light-theme-conformance"
  target: "task"
  operation: "execution"
  requirements_baseline: "not_applicable"
  input_requirements_baseline: "not_applicable"
  output_requirements_baseline: "not_applicable"
  phase: "implementation"
  status: "draft"
  creation_method: "plan"
  author: human user
  generate: AI Model
  owner_role: "software-engineer"
  created: "2026-09-10"
  updated: "2026-09-10"
refs:
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  artifact: "docs/workflow/tasks/o01/t06-light-theme-conformance.md"
  interview: "docs/workflow/interviews/i06-o01-frontend-style-conformance.md"
  impact_report: "not_available"
  upstream:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/workflow/tasks/o01/t02-token-repository.md"
    - "docs/workflow/tasks/o01/t05-bootstrap-csp.md"
  source_artifacts: []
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
relations:
  depends_on:
    - "docs/workflow/tasks/o01/t02-token-repository.md"
    - "docs/workflow/tasks/o01/t05-bootstrap-csp.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected: []
---

# Boundary: o01-t06-light-theme-conformance

> File name: `docs/workflow/boundaries/o01-t06-light-theme-conformance.md`

## 1. Purpose

控制 o01 Light Theme 16 畫面視覺合規（t06）執行單元的範圍與產出。此任務對齊所有 16 個 SPA 畫面在 light theme 下的視覺呈現與 `docs/design/*.html` 設計規格一致，覆蓋 1280px 桌面視圖及四個響應式斷點（1040/820/720/520px）。

## 2. Scope

### In Scope

* 16 個畫面元件 CSS 遷移至 `var(--color-*)` token（移除所有 hex/rgb/hsl 硬編碼色彩）
* 水平間距遷移至 CSS 邏輯屬性（移除所有 `padding/margin/border-left/right`）
* 1280px 視覺合規（色彩、字型 DM Sans 14px、間距 0.7× density、元件外觀）
* 4 個響應式斷點（1040/820/720/520px）layout 符合設計 `@media` 規則
* body 無水平捲軸；table 等寬內容在容器內捲動
* `npm run lint:colors` 零 match，`npm run lint:rtl` 零 match

### Out of Scope

* Dark theme 視覺合規（屬 t07）
* ar RTL layout（屬 t08）
* 多語字型（屬 t09）
* 元件 hover/focus/disabled 詳細狀態（屬 t09）
* `docs/design/` 設計檔案的任何修改（唯讀）

## 3. Constraints

| Type     | Constraint                                                                    |
| -------- | ----------------------------------------------------------------------------- |
| 色彩     | 所有元件 CSS 使用 `var(--color-*)` token，零 hex/rgb/hsl（CAS-FE-ASSURE-001） |
| 邏輯屬性 | 所有水平間距使用 CSS 邏輯屬性（CON-LOGIC-001）                                |
| 設計唯讀 | 不修改 `docs/design/` 任何設計頁面                                            |
| 字型     | `html { font-size: 14px }`；DM Sans 為主要字型（o01 §4）                      |

## 4. Inputs

| Artifact                     | Required use                                 |
| ---------------------------- | -------------------------------------------- |
| Objective                    | 16 畫面名稱、設計頁面路徑、斷點規格          |
| 16 個 `docs/design/*.html`   | 色彩、字型、間距、元件外觀的設計規格（唯讀） |
| Token Repository（t02 輸出） | `var(--color-*)` token 值                    |
| Bootstrap（t05 輸出）        | SPA 啟動序列就位，可視覺驗證                 |
| Gap Analysis（t01 輸出）     | 差距清單與 CSS 架構決策                      |

## 5. Expected Output

| Output                    | Path                           | Trace IDs | Acceptance condition                          |
| ------------------------- | ------------------------------ | --------- | --------------------------------------------- |
| 更新的元件 CSS（16 畫面） | `src/frontend/src/` 各元件目錄 | n/a       | `lint:colors` 零 match；16 畫面目視與設計一致 |

## 6. Traceability Rules

* 保留 `refs.objective`（o01）。
* 每個設計頁面對應的 CSS 變更必須可逐畫面追溯（Evidence 中記錄截圖）。
* 不引入設計規格以外的視覺樣式。

### 6.1 Expected Trace IDs

本任務產出元件 CSS 修改，對應 STS-TC-E2E-010（E2E 驗收），無獨立 Trace ID。

## 7. Open Questions

| #   | Question                                         | Owner             | Status                         |
| --- | ------------------------------------------------ | ----------------- | ------------------------------ |
| 1   | 視覺比對使用 Playwright 截圖輔助還是純人工目視？ | software-engineer | open（sts-b02 §7 Q1 人工決策） |
| 2   | 16 畫面是否全部存在於現有 SPA 路由中？           | software-engineer | open                           |

## 8. Confirmation

**Confirmed by:** draft
**Confirmed at:** —

> Signature: draft - not confirmed

## 9. Change Control

此 Boundary 由 `/adc-plan task o01` 建立（creation_method: plan）。t06 依賴 t02 + t05；為 o01 中工作量最大的任務（複雜度 L）。t06 完成後，t07 和 t08 可開始。
