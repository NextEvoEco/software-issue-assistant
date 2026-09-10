---
meta:
  type: boundary
  id: "o01-t04-locale-font-loader"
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
  artifact: "docs/workflow/tasks/o01/t04-locale-font-loader.md"
  interview: "docs/workflow/interviews/i06-o01-frontend-style-conformance.md"
  impact_report: "not_available"
  upstream:
    - "docs/specs/srs.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/workflow/tasks/o01/t02-token-repository.md"
  source_artifacts: []
  primary: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  related:
    - "docs/workflow/tasks/o01/t02-token-repository.md"
relations:
  depends_on:
    - "docs/workflow/tasks/o01/t02-token-repository.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "DC-STYLE-006"
    - "DC-STYLE-007"
---

# Boundary: o01-t04-locale-font-loader

> File name: `docs/workflow/boundaries/o01-t04-locale-font-loader.md`

## 1. Purpose

控制 o01 LocaleManager + FontLoader（t04）執行單元的範圍與產出。此任務實作 `LocaleManager`（9 locale → `{dir, needsCJK}` 靜態對應表，設定 `<html dir>`）與 `FontLoader`/`loadCJKFont()`（冪等 CJK CDN `<link>` 注入），為 RTL 版面與 CJK 字型的正確顯示提供基礎。

## 2. Scope

### In Scope

* `LocaleManager`：9 locale 靜態對應表（`en/es/fr/ru` → `{dir:"ltr",needsCJK:false}`；`zh-TW/zh-CN/ja/ko` → `{dir:"ltr",needsCJK:true}`；`ar` → `{dir:"rtl",needsCJK:false}`）
* `LocaleManager.init(locale)`：設定 `document.documentElement.setAttribute("dir", ...)`
* `FontLoader.loadCJKFont(locale)`：冪等 CJK CDN `<link>` 注入（若已存在相同 href 則不重複注入）
* CDN URL 格式：`https://fonts.googleapis.com/css2?family=Noto+Sans+{TC|SC|JP|KR}:wght@400;500;700&display=swap`
* ar 語系：不注入 CJK link，依賴系統字型 fallback

### Out of Scope

* CSP header 設定（屬 t05）
* Bootstrap 序列中 LocaleManager 的初始化時機（屬 t05）
* ar 語系 RTL 視覺合規（屬 t08）
* 多語字型視覺驗證（屬 t09）
* i18n 翻譯字串（屬業務功能範圍）

## 3. Constraints

| Type     | Constraint                                                                           |
| -------- | ------------------------------------------------------------------------------------ |
| 冪等     | `loadCJKFont()` 同一 locale 多次呼叫不重複注入 `<link>`（CIS-DC-FONT-002）           |
| CDN 格式 | Noto Sans CDN URL 格式固定（`fonts.googleapis.com/css2?family=...`），不使用舊版 API |
| dir      | 只有 `ar` 語系設定 `dir="rtl"`，其餘所有語系設定 `dir="ltr"`（CAS-FE-CON-002）       |

## 4. Inputs

| Artifact                     | Required use                                                         |
| ---------------------------- | -------------------------------------------------------------------- |
| Objective                    | 9 locale 對應規格、CJK CDN URL 格式、ar RTL 要求                     |
| `docs/specs/cas.md`          | CAS-FE-CON-002（dir 設定）、CAS-FE-INT-004（CSP font-src 預期 URL）  |
| `docs/specs/cis.md`          | CIS-DC-FONT-002（冪等注入）                                          |
| Token Repository（t02 輸出） | 基礎 CSS 環境已就位（t04 可平行執行，不強依賴但需 t02 完成才進 t05） |

## 5. Expected Output

| Output        | Path                                              | Trace IDs    | Acceptance condition              |
| ------------- | ------------------------------------------------- | ------------ | --------------------------------- |
| LocaleManager | `src/frontend/src/shared/locale/LocaleManager.ts` | DC-STYLE-006 | dir 設定正確；9 locale 對應表完整 |
| FontLoader    | `src/frontend/src/shared/fonts/FontLoader.ts`     | DC-STYLE-007 | 冪等注入；CJK CDN URL 格式正確    |

## 6. Traceability Rules

* 保留 `refs.objective`（o01）。
* CDN URL 格式必須與 CAS-FE-INT-004 所列的 CSP font-src 允許 domain 一致。
* 不引入 i18n 翻譯或業務邏輯。

### 6.1 Expected Trace IDs

* `DC-STYLE-006`（LocaleManager）
* `DC-STYLE-007`（FontLoader / loadCJKFont）

## 7. Open Questions

| #   | Question                                                          | Owner             | Status           |
| --- | ----------------------------------------------------------------- | ----------------- | ---------------- |
| 1   | LocaleManager 是 singleton 還是 class-based？                     | software-engineer | open             |
| 2   | ar 語系是否需要 `font-family` 規則加入 Arabic 系統字型 fallback？ | software-engineer | open（影響 t09） |

## 8. Confirmation

**Confirmed by:** draft
**Confirmed at:** —

> Signature: draft - not confirmed

## 9. Change Control

此 Boundary 由 `/adc-plan task o01` 建立（creation_method: plan）。t04 依賴 t02（Token Repository），可與 t03 平行執行。t04 完成後，t05 Bootstrap 統合方可開始。
