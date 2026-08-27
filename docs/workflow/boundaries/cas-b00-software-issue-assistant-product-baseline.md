---
meta:
  type: boundary
  id: "cas-b00-software-issue-assistant-product-baseline"
  target: "cas"
  operation: "specification"
  requirements_baseline: "srs"
  input_requirements_baseline: "not_applicable"
  output_requirements_baseline: "not_applicable"
  phase: "specification"
  status: "draft"
  creation_method: "generate"
  author: human user
  generate: AI Model
  owner_role: "coding-architect"
  created: "2026-08-27"
  updated: "2026-08-27"
refs:
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  artifact: "docs/specs/cas.md"
  interview: null
  impact_report: null
  upstream: []
  source_artifacts: []
  primary: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  related:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/engineering/architecture.md"
    - "docs/engineering/stack.md"
    - "docs/engineering/api.md"
    - "docs/engineering/testing.md"
relations:
  depends_on:
    - "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "CAS-ARCH-001"
    - "CAS-ARCH-002"
    - "CAS-ARCH-003"
    - "CAS-MOD-001"
    - "CAS-MOD-002"
    - "CAS-MOD-003"
    - "CAS-MOD-004"
    - "CAS-MOD-005"
    - "CAS-MOD-006"
    - "CAS-MOD-007"
    - "CAS-CON-001"
    - "CAS-CON-002"
    - "CAS-CON-003"
    - "CAS-CON-004"
    - "CAS-CON-005"
    - "CAS-INT-001"
    - "CAS-INT-002"
    - "CAS-INT-003"
    - "CAS-INT-004"
    - "CAS-ASSURE-001"
---

# 邊界：CAS

> 檔案名稱：`docs/workflow/boundaries/cas-b00-software-issue-assistant-product-baseline.md`

## 1. 目的

本邊界控制 `docs/specs/cas.md` 的 Coding Architecture Specification 產生作業。CAS 必須把 Objective 中已確認的技術方向整理成 coding architecture constraints、logical module boundaries、integration rules 與 assurance criteria，讓後續 CIS、CSS 與 implementation work 有可執行的架構護欄。

CAS 與 SRS/SDS 平行；可顯式引用目前 `srs` route、SRS、SDS 與 `docs/engineering/` 作為 related context，但不得把它們當成隱含 generation dependency，也不得重寫 requirements 或 abstract SDS design。

## 2. 範圍

### 範圍內

* 定義 React + TypeScript SPA、Python 3.12 + FastAPI REST API、SQLite、ChromaDB、OpenAI API、JWT 與 user-configured SMTP 的 coding architecture constraints。
* 定義 frontend、backend、auth/account、file ingestion、Problem Trace retrieval/answer、feedback/enrichment、storage 與 external adapter 的 logical module boundaries。
* 定義 module dependency direction、integration boundary、security guardrail、state ownership、retention/purge guardrail 與 observability guardrail。
* 記錄 `docs/engineering/` 目前仍是 template scaffold，implementation evidence pending。

### 範圍外

* 不產生 SRS、SDS、CIS、CSS、STS、source code、tests、task decomposition 或 evidence。
* 不定義具體 package/class/function/file structure。
* 不定義 concrete endpoint paths、database schemas、vector collection schemas、algorithm implementations 或 deployment scripts。
* 不新增未由 Objective 確認的 infrastructure 或 dependency。
* 不取代 downstream CSS 的 code structure ownership。

## 3. 約束

| 類型         | 約束                                                                                                 |
| ------------ | ---------------------------------------------------------------------------------------------------- |
| Role         | 本 artifact owner 是 `coding-architect`。                                                            |
| Traceability | 每個 CAS item 必須 trace 到 Objective 或 confirmed technical context；可附帶 SRS/SDS related trace。 |
| Stack        | CAS 必須保留已確認 stack，不得新增 Redis、SSR 或 mandatory mail SaaS。                               |
| Abstraction  | CAS 可定義 programming architecture guardrails，但不得落到 detailed file-level CSS。                 |
| Evidence     | `docs/engineering/` 目前為 template scaffold；不得把 placeholder 當成 implemented facts。            |

## 4. 輸入

| Artifact         | 必要用途                                                                           |
| ---------------- | ---------------------------------------------------------------------------------- |
| Objective        | 主要 outcome boundary 與 confirmed technical constraints。                         |
| Engineering docs | Related context；目前仍是 template scaffold，僅可用來記錄 implementation pending。 |
| SRS              | Related context；保留 selected `srs` route 與需求 trace awareness。                |
| SDS              | Related context；保留 CAS/SDS handoff alignment，不作為 hidden dependency。        |
| Impact report    | 不適用；目前沒有 impact report。                                                   |

## 5. 預期輸出

| 輸出                              | 路徑                | Trace IDs                  | 驗收條件                                                                                                        |
| --------------------------------- | ------------------- | -------------------------- | --------------------------------------------------------------------------------------------------------------- |
| Coding Architecture Specification | `docs/specs/cas.md` | 本 Boundary 列出的 `CAS-*` | CAS 遵循 template structure、保留 refs、維持在 Objective 技術範圍內，不定義 source code 或 CSS file structure。 |

## 6. 追溯規則

* 保留 `refs.objective` 與 `refs.boundary`。
* `refs.related` 可列出 SRS、SDS 與 engineering docs，但不得將 SRS/SDS 當成 CAS 的 hidden dependency。
* 每個 `CAS-*` item 必須宣告 source trace。
* 不得產生沒有 Trace ID 的 architectural constraint。
* 若 confirmed stack 或 implementation evidence 改變，必須 review 本 Boundary 與 CAS。

### 6.1 預期 Trace IDs

* `CAS-ARCH-001` 至 `CAS-ARCH-003`
* `CAS-MOD-001` 至 `CAS-MOD-007`
* `CAS-CON-001` 至 `CAS-CON-005`
* `CAS-INT-001` 至 `CAS-INT-004`
* `CAS-ASSURE-001`

## 7. 未決問題

| #   | 問題                                                                                                                                   | Owner                      | 狀態 |
| --- | -------------------------------------------------------------------------------------------------------------------------------------- | -------------------------- | ---- |
| 1   | 具體 repository source layout、dependency manifests、API routes、database schemas 與 test commands 尚未實作；CAS 僅能定義 guardrails。 | Architect / implementation | open |

## 8. 確認

**Confirmed by:** user command `/adc-generate cas`
**Confirmed at:** 2026-08-27 00:00

> Signature: draft boundary created by CAS generator from active Objective and confirmed technical context.

## 9. 變更控制

若 Objective、confirmed stack、engineering implementation evidence、selected baseline route 或 downstream architecture ownership 變更，必須將本 Boundary 與 `docs/specs/cas.md` 標記為需要 review。
