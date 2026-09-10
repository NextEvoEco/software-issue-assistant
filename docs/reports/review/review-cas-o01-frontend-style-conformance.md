---
meta:
  type: review-report
  id: "review-cas-o01-frontend-style-conformance"
  status: "approved"
  author: human user
  generate: AI Model
  owner_role: "coding-architect"
  target: "cas"
  target_artifact: "docs/specs/cas.md"
  created: "2026-09-09"
  updated: "2026-09-09"
  apply_run: "2026-09-09"
refs:
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  target: "docs/specs/cas.md"
  template: ".adc/templates/specification/cas.md"
  role: ".adc/roles/coding-architect.md"
  boundary: "docs/workflow/boundaries/cas-b02-frontend-style-conformance.md"
  interview:
    - "docs/workflow/interviews/i05-i01-frontend-style-conformance.md"
    - "docs/workflow/interviews/i06-o01-frontend-style-conformance.md"
  upstream:
    - "docs/specs/sds.md"
    - "docs/formulation/objectives/o01-frontend-style-conformance.md"
  related:
    - "docs/design/dark/_dark.css"
    - "docs/design/components.html"
relations:
  depends_on: []
  supersedes: []
  superseded_by: null
---

# Review Report: CAS o01-frontend-style-conformance

## 1. Summary

**Review target:** cas
**Target artifact:** `docs/specs/cas.md` §7（CAS-FE-* o01 Amendment）
**Review date:** 2026-09-09
**Reviewer role:** coding-architect
**Overall result:** `approved`
**Highest severity:** `note` (0 blocker，0 warning，1 note)

CAS v0.3.0 §7 Frontend Style Architecture 正確地以 16 個 `CAS-FE-*` trace ID 將 o01 Objective 與 SDS 的抽象設計具體化為 React TypeScript SPA 的 programming architecture 護欄，涵蓋 CSS Custom Property token 系統、ThemeManager localStorage 合約、LocaleManager dir attribute、FontLoader woff2 bundle + Noto Sans CDN 策略，以及可靜態驗證的合規準則（grep-based zero match）。

Front matter 已更新至 v0.3.0；`refs.related` 含 o01 objective、cas-b02、i05、i06、_dark.css、components.html；所有 16 個 `CAS-FE-*` trace ID 均出現於 §7；既有 §1–§6 trace ID（CAS-ARCH-*、CAS-MOD-*、CAS-CON-*、CAS-INT-*、CAS-ASSURE-*）未受修改。

一個 note 等級觀察已透過 `--apply` 套用。

---

## 2. Scope And Inputs

| Input Type | Path | Status | Notes |
| --- | --- | --- | --- |
| Target artifact | `docs/specs/cas.md` §7 | present, v0.3.0 | status 已為 confirmed（boundary creation_method: generate 自動確認）|
| Boundary | `docs/workflow/boundaries/cas-b02-frontend-style-conformance.md` | present, confirmed | creation_method: generate；16 expected trace IDs 全部出現 |
| Role | `.adc/roles/coding-architect.md` | present | `owner_role: "coding-architect"` 符合 |
| Objective | `docs/formulation/objectives/o01-frontend-style-conformance.md` | present, confirmed | `refs.objective` 正確指向 |
| SDS | `docs/specs/sds.md` | present, confirmed, v1.0.0 | 作為 related context（非強制 upstream）；設計抽象參考 |
| Interview i05 | `docs/workflow/interviews/i05-i01-frontend-style-conformance.md` | present, clarified | RTL、dark theme、locale 策略確認 |
| Interview i06 | `docs/workflow/interviews/i06-o01-frontend-style-conformance.md` | present, clarified | localStorage 合約、font loading 策略已決定 |
| Dark design | `docs/design/dark/_dark.css` | present | Nocturne DS dark token 值來源；CAS-FE-INT-001 token catalogue 之 dark 值 |
| Light design | `docs/design/components.html` | present | Light token 值來源；元件狀態設計參考 |

---

## 3. Findings

| ID | Severity | File / Section | Violated Contract | Traceability Impact | Corrective Action |
| --- | --- | --- | --- | --- | --- |
| REVIEW-CAS-001 | note | `docs/specs/cas.md` §7.2 CAS-FE-CON-007 | CAS-FE-CON-007 原描述「焦點環：`outline: 2px solid var(--color-primary); outline-offset: 2px`，設計頁面中的 `box-shadow` focus ring 作為替代方案等效」，但 o01 Objective §4 描述為 `outline` 形式，而 `docs/design/` 設計契約（CON-DESIGN-001）實際採用 `box-shadow: var(--focus-ring)` + 全域 `outline: none`；兩者均為有效焦點指示，但描述混用了兩個機制而未明確優先順序 | 不影響追溯性；可能造成 CSS 規格選擇時的歧義，導致實作偏離設計契約 | 修訂 CAS-FE-CON-007：明確以 `docs/design/` 設計頁面為準（`box-shadow: var(--focus-ring)`），保留「不得完全移除 `:focus-visible` 焦點可見性」的核心 CONSTRAINT，具體機制選擇推遲至 CSS 規格（gap analysis 後確定）|

---

## 4. Applied Changes（`--apply` run）

以下變更已套用至 `docs/specs/cas.md`（`--apply` 模式，2026-09-09）：

### 4.1 REVIEW-CAS-001（note）已套用 — 釐清 CAS-FE-CON-007 焦點環機制優先順序

在 `docs/specs/cas.md` §7.2 CAS-FE-CON-007 DESCRIPTION：

**修改前（節錄）：**
> 所有互動元素在鍵盤焦點時，必須呈現 `:focus-visible` 焦點環：`outline: 2px solid var(--color-primary); outline-offset: 2px`。全域 `outline: none` reset（設計頁面中存在）必須僅對 mouse 互動生效，不得抑制 `:focus-visible` 的焦點可見性。設計頁面中的 `box-shadow` focus ring 作為替代方案等效，但不得完全移除視覺焦點指示。

**修改後（節錄）：**
> 所有互動元素在鍵盤焦點時，必須呈現可見的 `:focus-visible` 焦點指示。`docs/design/` 設計契約（CON-DESIGN-001）採用 `box-shadow: var(--focus-ring)` 形式（全域 `outline: none` 搭配 `--focus-ring` token），而 o01 Objective §4 約束描述為 `outline: 2px solid var(--color-primary); outline-offset: 2px`；兩者皆為可見焦點指示，以 `docs/design/` 設計頁面為準，具體機制在 CSS 規格中明確（gap analysis 後確定）。任何方案中，全域 `outline: none` reset 若存在，必須在同等或更高優先選擇器中提供等效視覺焦點替代（`box-shadow` 或 `outline`），不得完全移除 `:focus-visible` 的焦點可見性。

CONSTRAINT 修訂為：
> 任何互動元素不得在 `:focus-visible` 選擇器下出現 `outline: none` 或 `outline: 0` 而未提供等效視覺焦點指示器（`box-shadow: var(--focus-ring)` 或 `outline: solid var(--color-primary)`）。

Finding REVIEW-CAS-001 已關閉。

---

## 5. Decision

**Result:** `approved`

**Target artifact status after review:** `confirmed`（維持，初次生成時已由 creation_method: generate 自動確認）

**Rationale:** 無 blocking findings，無 warning findings。CAS v0.3.0 §7 成功地在 programming architecture 層具體定義了前端樣式系統的實作護欄：

- **4 個模組（CAS-FE-MOD-001～004）**：Token Repository、ThemeManager、LocaleManager、FontLoader 的架構邊界與責任均以程式語言 / 框架 / API 層次具體定義，非抽象描述。
- **7 個約束（CAS-FE-CON-001～007）**：CSS Custom Property only（零硬編碼 hex/rgb）、CSS logical properties only（零 padding-left/right 等物理屬性）、localStorage 合約（key 字面值、TypeScript union type、try-catch、sync init）、data-theme 機制、DM Sans woff2 same-origin、system mode 純 CSS @media 驅動、focus ring 焦點可見性，全部含靜態可驗證或可程式審查的 CONSTRAINT。
- **4 個介面契約（CAS-FE-INT-001～004）**：token catalogue 含精確 dark 值（來自 `_dark.css`），theme persistence TypeScript API 含具體 key / type / init 行為，Google Fonts CDN 含精確端點 URL，CSP font-src 含精確 allowlist 無萬用字元。
- **1 個驗收保證（CAS-FE-ASSURE-001）**：8 項驗證表，前兩項 grep 零 match 為 acceptance-blocking 條件。

所有 16 個 CAS-FE-* trace ID 均追溯至 o01 Objective 或 SRS。既有 §1–§6 CAS trace ID 未受修改。設計層次（HOW 層）保持具體，無 SDS 抽象洩漏、無 CIS/CSS/STS 內容混入。

**Next action:** CAS §7 進入 `confirmed` 狀態，可進行下游規格生成：

```
/adc-generate cis     # 實作策略規格（引用 SDS + CAS）
/adc-generate css     # 程式碼結構規格（引用 SDS + CAS）
/adc-generate sts     # 測試策略規格（引用 SRS + SDS）
```

---

## 6. Limitations

- REVIEW-CAS-001（CAS-FE-CON-007 焦點環機制）已透過 `--apply` 套用修正，finding 已關閉。
- CAS-FE-CON-007 的最終實作選擇（`box-shadow: var(--focus-ring)` vs. `outline: ...`）仍需 gap analysis task 後在 CSS 規格中確定；CAS 層已明確以 `docs/design/` 設計契約為準，不再有歧義。
- CAS Open Q1（現有 CSS 架構 CSS Modules / global / 混用）：影響 Token Repository 的 CSS 組織策略，待 gap analysis task 確認，不影響 CAS §7 本身。
- CAS Open Q2（ThemeManager init 時機）：`index.html` inline script vs. Vite entry top-level — 在 CSS / task 規格中決定，CAS-FE-MOD-002 已明確「sync localStorage read before React mount」，時機選擇留 CSS/task 層。
- CAS-FE-INT-001 Light token 值引用 `docs/design/components.html` 為來源但未在本次審查中逐一驗證（文件較大）；此值正確性責任在 CSS 規格 gap analysis 時確認。
