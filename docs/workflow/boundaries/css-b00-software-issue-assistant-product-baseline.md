---
meta:
  type: boundary
  id: "css-b00-software-issue-assistant-product-baseline"
  target: "css"
  operation: "specification"
  requirements_baseline: "srs"
  input_requirements_baseline: "not_applicable"
  output_requirements_baseline: "not_applicable"
  phase: "specification"
  status: "draft"
  creation_method: "generate"
  author: human user
  generate: AI Model
  owner_role: "structure-designer"
  created: "2026-08-27"
  updated: "2026-08-27"
refs:
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  artifact: "docs/specs/css.md"
  interview: docs/workflow/interviews/css-i00-software-issue-assistant-product-baseline.md
  impact_report: null
  upstream:
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
  source_artifacts: []
  primary: "docs/specs/cis.md"
  related:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/workflow/interviews/cas-i00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/interviews/cis-i00-software-issue-assistant-product-baseline.md"
relations:
  depends_on:
    - "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "PK-FE-001"
    - "PK-FE-002"
    - "PK-BE-001"
    - "PK-BE-002"
    - "PK-BE-003"
    - "PK-BE-004"
    - "CL-AUTH-001"
    - "CL-FILES-001"
    - "CL-SEARCH-001"
    - "CL-FEEDBACK-001"
    - "FN-AUTH-001"
    - "FN-FILES-001"
    - "FN-SEARCH-001"
    - "FN-FEEDBACK-001"
    - "FL-FE-001"
    - "FL-FE-002"
    - "FL-BE-001"
    - "FL-BE-002"
    - "FL-BE-003"
    - "FL-BE-004"
---

# 邊界：CSS

> 檔案名稱：`docs/workflow/boundaries/css-b00-software-issue-assistant-product-baseline.md`

## 1. 目的

本邊界控制 `docs/specs/css.md` 的 Coding Structure Specification 產生作業。CSS 必須依 `docs/specs/cas.md` 與 `docs/specs/cis.md` 定義 concrete code structure blueprint，包括 package、module、class/function responsibility 與 file path structure。

CSS 只描述「需要哪些結構」與「各結構的責任」，不得描述 algorithm、control flow、source code、test code 或實作細節。

## 2. 範圍

### 範圍內

* 定義 frontend 與 backend 的 planned package/module hierarchy。
* 定義與 Auth、Settings、Files、Search、Feedback、storage、retrieval、AI、SMTP、audit/retention 相關的 structural elements。
* 定義 class/function/file-level structural responsibilities 與 trace links。
* 保留 `CAS + CIS -> CSS` 的 dependency graph。

### 範圍外

* 不產生 STS、source code、tests、task decomposition 或 evidence。
* 不定義 function body、algorithm、control flow、business logic 或 concrete schema details。
* 不重寫 SRS requirements、SDS design、CAS constraints 或 CIS decisions。
* 不聲稱 repository source layout 已存在；本 CSS 是 implementation blueprint。

## 3. 約束

| 類型             | 約束                                                                         |
| ---------------- | ---------------------------------------------------------------------------- |
| Dependency       | CSS 依賴 `CAS + CIS`，不依賴 STS、source code 或 test code。                 |
| Structure        | CSS 可定義 planned paths、packages、classes、functions 與 responsibilities。 |
| Behavior         | CSS 不得定義 algorithms、control flow 或 implementation behavior。           |
| Traceability     | 每個 structural item 必須 trace 到 CAS 與/或 CIS IDs。                       |
| Repository state | 目前 source layout 尚未實作；所有 path 是 planned structure。                |

## 4. 輸入

| Artifact         | 必要用途                                                                   |
| ---------------- | -------------------------------------------------------------------------- |
| Objective        | 保留 end-to-end traceability 與完整產品 scope。                            |
| CAS              | 定義 architectural boundaries、constraints 與 interface architecture。     |
| CIS              | 定義 conceptual implementation guidance 與 implementation interpretation。 |
| Interview record | CAS/CIS interviews 提供 handoff clarification。                            |
| Impact report    | 不適用；目前沒有 impact report。                                           |

## 5. 預期輸出

| 輸出                           | 路徑                | Trace IDs                                         | 驗收條件                                                                                                     |
| ------------------------------ | ------------------- | ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Coding Structure Specification | `docs/specs/css.md` | 本 Boundary 列出的 `PK-*`、`CL-*`、`FN-*`、`FL-*` | CSS 保留 refs、遵守 CAS/CIS scope、每個 structural item 都 trace 到 CAS/CIS，且不產生 source code 或 tests。 |

## 6. 追溯規則

* 保留 `refs.objective`、`refs.boundary`、`refs.upstream`。
* 每個 `PK-*`、`CL-*`、`FN-*`、`FL-*` item 必須包含 CAS 或 CIS trace。
* CSS path 是 planned path，不代表檔案已存在。
* 不得產生沒有 Trace ID 的 structural item。
* 若 CAS 或 CIS 變更，必須 review 本 Boundary 與 CSS。

### 6.1 預期 Trace IDs

* `PK-FE-001` 至 `PK-FE-002`
* `PK-BE-001` 至 `PK-BE-004`
* `CL-AUTH-001`
* `CL-FILES-001`
* `CL-SEARCH-001`
* `CL-FEEDBACK-001`
* `FN-AUTH-001`
* `FN-FILES-001`
* `FN-SEARCH-001`
* `FN-FEEDBACK-001`
* `FL-FE-001` 至 `FL-FE-002`
* `FL-BE-001` 至 `FL-BE-004`

## 7. 未決問題

| #   | 問題                                                                                                                                                     | Owner          | 狀態 |
| --- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------- | ---- |
| 1   | 實際 repository source layout、dependency manifests 與 framework bootstrapping 尚未建立；CSS path 需在 source generation 或 implementation task 中落地。 | implementation | open |

## 8. 確認

**Confirmed by:** user command `/adc-generate css`
**Confirmed at:** 2026-08-27 00:00

> Signature: draft boundary created by CSS generator from unique CAS and CIS upstream artifacts.

## 9. 變更控制

若 CAS、CIS、Objective、selected requirements baseline route 或 repository implementation conventions 變更，必須將本 Boundary 與 `docs/specs/css.md` 標記為需要 review。
