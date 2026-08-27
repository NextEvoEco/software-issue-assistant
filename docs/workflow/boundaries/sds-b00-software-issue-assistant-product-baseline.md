---
meta:
  type: boundary
  id: "sds-b00-software-issue-assistant-product-baseline"
  target: "sds"
  operation: "specification"
  requirements_baseline: "srs"
  input_requirements_baseline: "srs"
  output_requirements_baseline: "not_applicable"
  phase: "specification"
  status: "draft"
  creation_method: "generate"
  author: human user
  generate: AI Model
  owner_role: "system-designer"
  created: "2026-08-27"
  updated: "2026-08-27"
refs:
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  artifact: "docs/specs/sds.md"
  requirements_baseline: "docs/specs/srs.md"
  interview: null
  impact_report: null
  upstream:
    - "docs/specs/srs.md"
    - "docs/workflow/boundaries/srs-b00-software-issue-assistant-product-baseline.md"
  source_artifacts: []
  primary: "docs/specs/srs.md"
  related:
    - "docs/design/ui-components.md"
    - "docs/design/login.html"
    - "docs/design/logout_confirmation.html"
    - "docs/design/account_locked.html"
    - "docs/design/forbidden.html"
    - "docs/design/user_management.html"
    - "docs/design/audit_log.html"
    - "docs/design/smtp_settings.html"
    - "docs/design/personal_settings.html"
    - "docs/design/file_upload.html"
    - "docs/design/file_list.html"
    - "docs/design/issue_trace_chat.html"
    - "docs/design/chat_history.html"
    - "docs/design/feedback_history.html"
relations:
  depends_on:
    - "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
    - "docs/specs/srs.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "SDS-DES-001"
    - "SDS-DES-002"
    - "SDS-CMP-001"
    - "SDS-CMP-002"
    - "SDS-CMP-003"
    - "SDS-CMP-004"
    - "SDS-CMP-005"
    - "SDS-CMP-006"
    - "SDS-CMP-007"
    - "SDS-CMP-008"
    - "SDS-CMP-009"
    - "SDS-FLOW-001"
    - "SDS-FLOW-002"
    - "SDS-FLOW-003"
    - "SDS-FLOW-004"
    - "SDS-FLOW-005"
    - "SDS-INT-001"
    - "SDS-INT-002"
    - "SDS-INT-003"
    - "SDS-INT-004"
    - "SDS-XCUT-001"
    - "SDS-XCUT-002"
    - "SDS-XCUT-003"
    - "SDS-XCUT-004"
    - "SDS-ERR-001"
    - "SDS-OPS-001"
    - "SDS-OPS-002"
---

# 邊界：SDS

> 檔案名稱：`docs/workflow/boundaries/sds-b00-software-issue-assistant-product-baseline.md`

## 1. 目的

本邊界控制 `docs/specs/sds.md` 的 Software Design Specification 產生作業。SDS 必須把 consolidated SRS baseline 轉換成抽象系統設計，包括系統設計概念、component responsibilities、interaction/data flows、interface contracts、cross-cutting concerns、error handling 與 operational design。

SDS 必須保持在 abstract design 層級，不得定義程式語言語法、file-level code organization、具體 algorithm implementation、dependency version、endpoint path、database schema 或 deployment script。

## 2. 範圍

### 範圍內

* 從 `docs/specs/srs.md` 的 `srs` requirements baseline 產生 SDS。
* 定義 Auth、Settings、Files、Search、Feedback、UI shell、storage、AI/SMTP adapter 與 audit/operation 相關的抽象 component responsibilities。
* 定義 upload-to-index、search consultation、feedback-to-enrichment、authentication 與 administration flows。
* 定義 UI、API、data/storage 與 external service adapter 的 conceptual interface。
* 定義 security、traceability、field coverage consistency、accessibility、retention 與 observability 等 cross-cutting concerns。
* 每個 design item 必須追溯到 SRS trace ID。

### 範圍外

* 不建立或修改 CAS、CIS、CSS、STS、source code、test code、task decomposition 或 evidence。
* 不定義具體 API endpoint path、database table schema、vector collection schema、class/function/module path 或 package structure。
* 不變更已確認 technology stack，不新增未核准 infrastructure。
* 不重新定義需求；需求來源只使用 selected SRS baseline。
* 不混用 role-split SFR/SNFR/SBA artifact。

## 3. 約束

| 類型         | 約束                                                                                                                                      |
| ------------ | ----------------------------------------------------------------------------------------------------------------------------------------- |
| Baseline     | SDS 必須只使用 `docs/specs/srs.md` 作為 requirements baseline。                                                                           |
| 抽象層級     | SDS 只描述抽象設計，不描述 coding-level implementation。                                                                                  |
| Traceability | 每個 design item 必須包含 SRS trace links。                                                                                               |
| Stack        | 設計需保留 React + TypeScript SPA、Python 3.12 + FastAPI REST API、SQLite、ChromaDB、OpenAI API、JWT 與 user-configured SMTP 的既有約束。 |
| UI           | UI design 必須追溯到 `docs/design/` 與 `docs/design/ui-components.md`。                                                                   |
| Data         | 後端不得持久化 user conversation history；feedback 與 New Issue records 是明確例外。                                                      |
| Retention    | Audit logs 保留 90 天；deleted files 30 天可恢復，90 天後 purge file content 與 indexed content。                                         |

## 4. 輸入

| Artifact         | 必要用途                                                               |
| ---------------- | ---------------------------------------------------------------------- |
| Objective        | 提供完整產品 scope、限制與成功條件。                                   |
| SRS              | 作為唯一 requirements baseline，所有 SDS items 必須追溯到此 baseline。 |
| SRS Boundary     | 提供 SRS scope 與 baseline route。                                     |
| Interview record | 不直接作為 SDS baseline；已由 SRS 吸收。                               |
| Impact report    | 不適用；目前沒有 impact report。                                       |

## 5. 預期輸出

| 輸出                          | 路徑                | Trace IDs                  | 驗收條件                                                                                                                             |
| ----------------------------- | ------------------- | -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| Software Design Specification | `docs/specs/sds.md` | 本 Boundary 列出的 `SDS-*` | SDS 遵循 template structure、保留 refs、只使用 SRS baseline、維持 abstract design level，且每個 design item 都具備 SRS trace links。 |

## 6. 追溯規則

* 保留 `refs.objective`、`refs.boundary` 與 `refs.requirements_baseline`。
* 所有 SDS design items 必須追溯到 `docs/specs/srs.md` 的 `FR-*`、`NFR-*`、`BA-*` 或 `CON-*` IDs。
* 不得將 CAS、CIS、CSS、STS 或 source code 的 implementation details 移入 SDS。
* 不得產生沒有 Trace ID 的 design item。
* 修改 scope 時必須先更新本 Boundary。

### 6.1 預期 Trace IDs

* `SDS-DES-001` 至 `SDS-DES-002`
* `SDS-CMP-001` 至 `SDS-CMP-009`
* `SDS-FLOW-001` 至 `SDS-FLOW-005`
* `SDS-INT-001` 至 `SDS-INT-004`
* `SDS-XCUT-001` 至 `SDS-XCUT-004`
* `SDS-ERR-001`
* `SDS-OPS-001` 至 `SDS-OPS-002`

## 7. 未決問題

| #   | 問題                                                 | Owner      | 狀態     |
| --- | ---------------------------------------------------- | ---------- | -------- |
| 1   | 無。SDS 可依目前 SRS baseline 產生 abstract design。 | Human / AI | resolved |

## 8. 確認

**Confirmed by:** user command `/adc-generate sds`
**Confirmed at:** 2026-08-27 00:00

> Signature: draft boundary created by SDS generator from active SRS baseline.

## 9. 變更控制

若 SRS baseline、technology constraints、UI contract、retention policy、conversation storage rule 或 feedback/enrichment rules 變更，必須將本 Boundary 與 `docs/specs/sds.md` 標記為需要 review。
