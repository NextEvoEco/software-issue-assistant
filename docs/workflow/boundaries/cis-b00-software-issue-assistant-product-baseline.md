---
meta:
  type: boundary
  id: "cis-b00-software-issue-assistant-product-baseline"
  target: "cis"
  operation: "specification"
  requirements_baseline: "srs"
  input_requirements_baseline: "not_applicable"
  output_requirements_baseline: "not_applicable"
  phase: "specification"
  status: "draft"
  creation_method: "generate"
  author: human user
  generate: AI Model
  owner_role: "implementation-analyst"
  created: "2026-08-27"
  updated: "2026-08-27"
refs:
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  artifact: "docs/specs/cis.md"
  interview: docs/workflow/interviews/cis-i00-software-issue-assistant-product-baseline.md
  impact_report: null
  upstream:
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
  source_artifacts: []
  primary: "docs/specs/sds.md"
  related:
    - "docs/specs/srs.md"
    - "docs/workflow/interviews/sds-i00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/interviews/cas-i00-software-issue-assistant-product-baseline.md"
relations:
  depends_on:
    - "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "DC-FOUND-001"
    - "DC-FOUND-002"
    - "DC-AUTH-001"
    - "DC-AUTH-002"
    - "DC-SETTINGS-001"
    - "DC-FILE-001"
    - "DC-FILE-002"
    - "DC-SEARCH-001"
    - "DC-SEARCH-002"
    - "DC-FEEDBACK-001"
    - "DC-FEEDBACK-002"
    - "DC-UI-001"
    - "DC-OPS-001"
---

# 邊界：CIS

> 檔案名稱：`docs/workflow/boundaries/cis-b00-software-issue-assistant-product-baseline.md`

## 1. 目的

本邊界控制 `docs/specs/cis.md` 的 Conceptual Implementation Specification 產生作業。CIS 必須說明如何在 CAS coding architecture constraints 內套用 SDS abstract design，產生 conceptual implementation guidance、design-to-architecture mapping、integration patterns、implementation sequencing 與 technical considerations。

## 2. 範圍

### 範圍內

* 使用 `docs/specs/sds.md` 與 `docs/specs/cas.md` 作為上游輸入。
* 定義 foundation、identity/access、settings、file/evidence、search/answer、feedback/enrichment、UI/state 與 operations 的 conceptual implementation decisions。
* 每個 guidance item 必須 trace 到 SDS 與/或 CAS IDs，並可附帶 SRS trace awareness。
* 記錄 implementation sequencing 與 integration pattern，但保持 declarative、conceptual，不寫可執行流程或 source code。

### 範圍外

* 不產生 CSS、STS、source code、tests、task decomposition 或 evidence。
* 不定義 algorithm、control flow、package/class/function/file structure。
* 不重新定義 SRS requirements、SDS abstract design 或 CAS constraints。
* 不做未確認 technology choice。

## 3. 約束

| 類型         | 約束                                                                           |
| ------------ | ------------------------------------------------------------------------------ |
| Dependency   | CIS 依賴 `SDS + CAS`，不依賴 CSS、STS、source code 或 test code。              |
| Scope        | CIS 必須保持 conceptual implementation guidance。                              |
| Traceability | 每個 `DC-*` item 必須 trace 到 SDS 或 CAS。                                    |
| Baseline     | 保留 selected `srs` requirements baseline route，不混用 role-split artifacts。 |
| Structure    | 詳細 code structure 由 CSS 負責，CIS 不得提前定義。                            |

## 4. 輸入

| Artifact         | 必要用途                                                |
| ---------------- | ------------------------------------------------------- |
| Objective        | 保留 end-to-end traceability 與完整產品 scope。         |
| SDS              | 定義 CIS 要解釋與套用的 abstract design。               |
| CAS              | 定義 CIS 必須遵守的 coding architecture constraints。   |
| Interview record | SDS/CAS interviews 作為 related clarification context。 |
| Impact report    | 不適用；目前沒有 impact report。                        |

## 5. 預期輸出

| 輸出                                    | 路徑                | Trace IDs                 | 驗收條件                                                                                                           |
| --------------------------------------- | ------------------- | ------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| Conceptual Implementation Specification | `docs/specs/cis.md` | 本 Boundary 列出的 `DC-*` | CIS 保留 refs、遵守 SDS/CAS scope、每個 guidance item 都 trace 到 SDS/CAS，且不定義 source code 或 CSS structure。 |

## 6. 追溯規則

* 保留 `refs.objective`、`refs.boundary`、`refs.upstream`。
* 每個 `DC-*` item 必須包含 `SDS` 或 `CAS` trace。
* 可引用 SRS IDs 作為 requirements awareness，但不得直接從 SRS 產生新 CIS scope。
* 不得產生沒有 Trace ID 的 conceptual decision。
* 若 SDS 或 CAS 變更，必須 review 本 Boundary 與 CIS。

### 6.1 預期 Trace IDs

* `DC-FOUND-001` 至 `DC-FOUND-002`
* `DC-AUTH-001` 至 `DC-AUTH-002`
* `DC-SETTINGS-001`
* `DC-FILE-001` 至 `DC-FILE-002`
* `DC-SEARCH-001` 至 `DC-SEARCH-002`
* `DC-FEEDBACK-001` 至 `DC-FEEDBACK-002`
* `DC-UI-001`
* `DC-OPS-001`

## 7. 未決問題

| #   | 問題                                                                                                                                | Owner          | 狀態 |
| --- | ----------------------------------------------------------------------------------------------------------------------------------- | -------------- | ---- |
| 1   | 具體 source layout、dependency manifests、API routes 與 schemas 尚未存在；CIS 只提供 conceptual guidance，CSS/source 階段需再落地。 | implementation | open |

## 8. 確認

**Confirmed by:** user command `/adc-generate cis`
**Confirmed at:** 2026-08-27 00:00

> Signature: draft boundary created by CIS generator from unique SDS and CAS upstream artifacts.

## 9. 變更控制

若 SDS、CAS、Objective 或 selected requirements baseline route 變更，必須將本 Boundary 與 `docs/specs/cis.md` 標記為需要 review。
