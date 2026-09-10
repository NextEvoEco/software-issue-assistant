---
meta:
  type: boundary
  id: "o01-t05-bootstrap-csp"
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
  artifact: "docs/workflow/tasks/o01/t05-bootstrap-csp.md"
  interview: "docs/workflow/interviews/i06-o01-frontend-style-conformance.md"
  impact_report: "not_available"
  upstream:
    - "docs/specs/srs.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/workflow/tasks/o01/t02-token-repository.md"
    - "docs/workflow/tasks/o01/t03-theme-manager.md"
    - "docs/workflow/tasks/o01/t04-locale-font-loader.md"
  source_artifacts: []
  primary: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  related:
    - "docs/workflow/tasks/o01/t02-token-repository.md"
    - "docs/workflow/tasks/o01/t03-theme-manager.md"
    - "docs/workflow/tasks/o01/t04-locale-font-loader.md"
relations:
  depends_on:
    - "docs/workflow/tasks/o01/t02-token-repository.md"
    - "docs/workflow/tasks/o01/t03-theme-manager.md"
    - "docs/workflow/tasks/o01/t04-locale-font-loader.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "DC-STYLE-008"
---

# Boundary: o01-t05-bootstrap-csp

> File name: `docs/workflow/boundaries/o01-t05-bootstrap-csp.md`

## 1. Purpose

控制 o01 Bootstrap 統合 + CSP（t05）執行單元的範圍與產出。此任務將 t02/t03/t04 建立的四個模組以正確初始化順序整合至 SPA 啟動序列，並設定 `font-src` CSP header，確保無主題閃爍（FOCT）、無 RTL layout 跳動，且 Noto Sans CJK CDN 請求不被 CSP 阻擋。

## 2. Scope

### In Scope

* 確認並固定 bootstrap 初始化順序（Token CSS → initTheme → React mount → LocaleManager → FontLoader）
* Token CSS bundle 確保在 React 首次 render 前可用（critical CSS 策略）
* CSP `font-src: 'self' https://fonts.googleapis.com https://fonts.gstatic.com` 設定（HTTP header 或 `<meta http-equiv>`）
* Bootstrap integration 測試（STS-TC-INT-012）
* 無 FOCT 驗證（Performance 面板或首次渲染截圖）

### Out of Scope

* 各模組的功能實作（屬 t02/t03/t04）
* 視覺合規（16 畫面）— 屬 t06/t07/t08
* 元件 CSS 的 RTL 遷移 — 屬 t06/t08

## 3. Constraints

| Type         | Constraint                                                                             |
| ------------ | -------------------------------------------------------------------------------------- |
| 順序         | initTheme() 必須在 React root mount 之前完成                                           |
| CSP          | 不得使用萬用字元（`font-src *`），必須精確列出 CAS-FE-INT-004 的 URL（CAS-FE-INT-004） |
| Critical CSS | Token CSS bundle 不得因 Vite code splitting 而延遲載入                                 |

## 4. Inputs

| Artifact                               | Required use                                      |
| -------------------------------------- | ------------------------------------------------- |
| Objective                              | Bootstrap 序列規格（STS-TC-INT-012 的四步驟順序） |
| Token Repository（t02 輸出）           | `shared/styles/tokens.css` 路徑與 bundle 策略     |
| ThemeManager（t03 輸出）               | `initTheme()` 函式匯出路徑                        |
| LocaleManager + FontLoader（t04 輸出） | 初始化 API 介面                                   |
| `docs/specs/cas.md`                    | CAS-FE-INT-004（CSP font-src 精確 URL 列表）      |

## 5. Expected Output

| Output                     | Path                                                    | Trace IDs    | Acceptance condition                                                     |
| -------------------------- | ------------------------------------------------------- | ------------ | ------------------------------------------------------------------------ |
| Bootstrap 序列設定         | `src/frontend/index.html` 或 `src/frontend/src/main.ts` | DC-STYLE-008 | 四步驟順序正確；無 FOCT                                                  |
| CSP font-src 設定          | FastAPI middleware 或 `index.html <meta>`               | DC-STYLE-008 | 包含 `'self' fonts.googleapis.com fonts.gstatic.com`；Console 無阻擋錯誤 |
| Bootstrap integration 測試 | `src/frontend/src/__tests__/bootstrap.test.ts`          | DC-STYLE-008 | STS-TC-INT-012 通過                                                      |

## 6. Traceability Rules

* 保留 `refs.objective`（o01）。
* CSP header 值必須與 CAS-FE-INT-004 完全一致，不得擴展或縮減。
* Bootstrap 順序的每一步驟必須對應 STS-TC-INT-012 的 GIVEN/WHEN/THEN。

### 6.1 Expected Trace IDs

* `DC-STYLE-008`（Bootstrap 序列 + CSP）

## 7. Open Questions

| #   | Question                                                               | Owner             | Status |
| --- | ---------------------------------------------------------------------- | ----------------- | ------ |
| 1   | CSP 設定在 FastAPI middleware（共用 header）還是 `index.html <meta>`？ | software-engineer | open   |
| 2   | Vite 是否需要 `build.cssCodeSplit: false` 確保 Token CSS 不延遲？      | software-engineer | open   |

## 8. Confirmation

**Confirmed by:** draft
**Confirmed at:** —

> Signature: draft - not confirmed

## 9. Change Control

此 Boundary 由 `/adc-plan task o01` 建立（creation_method: plan）。t05 依賴 t02、t03、t04 全部完成。t05 完成後，t06 Light Theme 合規可開始。
