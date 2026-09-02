---
meta:
  type: interview
  id: "css-i01-llm-connection-model-configuration"
  title: "CSS Boundary Clarification — LLM Connection And Model Configuration"
  category: "interview-css"
  target: "boundary"
  requirements_baseline: "srs"
  track: "requirement"
  status: "clarified"
  source: "boundary review"
  author: human user
  generate: AI Model
  created: "2026-08-31"
  updated: "2026-08-31"
  owner_role: "structure-designer"
refs:
  target: "docs/workflow/boundaries/css-b01-llm-connection-model-configuration.md"
  boundary: "docs/workflow/boundaries/css-b01-llm-connection-model-configuration.md"
  primary: "docs/workflow/boundaries/css-b01-llm-connection-model-configuration.md"
  related:
    - "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/workflow/boundaries/css-b00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/interviews/cas-i01-llm-connection-model-configuration.md"
    - "docs/workflow/interviews/cis-i01-llm-connection-model-configuration.md"
relations:
  supersedes: []
  superseded_by: null
---

# Interview: CSS Boundary Clarification — LLM Connection And Model Configuration

---

## 1. Goal Of This Interview

> What uncertainty is this interview trying to remove?

`/adc-plan css` 為 Objective `o01-llm-connection-model-configuration` 產生了草稿 Boundary
`css-b01-llm-connection-model-configuration`，並記錄了兩個未決問題：(1) `CL-LLM-001`
（LLM 設定的 structural class）要拆分成多個 class，還是維持單一 class；(2) LLM 設定
structure 要納入既有 `PK-BE-003`/`PK-BE-004` package，還是需要獨立新 package。

---

## 2. Context

> What does the interviewer need to know before asking questions?

* CSS 的 change-impact 來源是 `cas-b01`/`cis-b01` 兩個上游 Boundary 各自變更的 Trace ID。
* 既有 `docs/specs/css.md`（v0.1.1，`confirmed`）的慣例：每個 domain（Auth、Files、Search、
  Feedback）各有一個 service class（如 `ConsultationService`、`FeedbackEnrichmentService`）
  與一個對應的 primary public function（如 `run_consultation`、`submit_feedback`），且都
  歸屬於既有 `PK-BE-003`（backend service package）與 `PK-BE-004`（backend adapter/
  persistence package）兩個既有 package，沒有為個別 domain 另立 package。
* `docs/workflow/interviews/cis-i01-llm-connection-model-configuration.md` 已確認 CIS 層的
  `DC-LLM-002`（save/test-connection + blocking）維持合併，不拆分成多個 guidance item；
  但 `DC-LLM-003`（runtime connection observability）本來就是獨立的 CIS item，與
  `DC-LLM-001`/`DC-LLM-002` 分開。

---

## 3. Questions And Answers

### Q1: CL-LLM-001 拆分 vs 維持單一 class

**Question:** `CL-LLM-001`（LLM 設定的 structural class）要拆分成多個 class（例如設定讀寫
vs. save/test-connection vs. connection state 觀察），還是維持單一 class 涵蓋所有 LLM 設定
責任？

**Recommendation:** 維持單一 class。

**Rationale:** 與既有 `css.md` 的慣例一致（`FileLifecycleService`、`ConsultationService`、
`FeedbackEnrichmentService` 都是單一 service class 涵蓋整個 domain 的所有責任），且
`cis-i01` 已將 `DC-LLM-002`（save/test/blocking）合併，CSS 層跟隨同樣粒度可保持一致性。

**Impact Assessment:** 維持單一 class 減少 Trace ID 數量，但一個 class 會同時擁有「設定
變更」與「唯讀觀察」兩種不同性質的責任。拆分會多一個 Trace ID，但責任邊界更清楚，且
`DC-LLM-003`（connection observability）在 CIS 層本來就是獨立 item，拆分後 CSS 層的
class 邊界能更直接對應 CIS guidance 邊界。

**Answer:** 拆分為多個 class。

**Answered by:** user

**Status:** answered

---

### Q2: LLM 設定 structure 歸屬既有 package vs 新 package

**Question:** LLM 設定的 structure 要納入既有 `PK-BE-003`（backend service package）/
`PK-BE-004`（backend adapter package），還是需要獨立新 package（例如 `PK-BE-005`）？

**Recommendation:** 納入既有 package。

**Rationale:** `PK-BE-003`/`PK-BE-004` 本來就是涵蓋所有 domain 的 service/adapter 分組，
不是為每個 domain 另建 package；LLM 設定沒有特殊到需要獨立 package 的理由。

**Impact Assessment:** 納入既有 package 不新增 package 數量，維持既有 4-package 結構穩定。
新增獨立 package 會增加頂層結構數量，且與既有慣例不一致。

**Answer:** 納入既有 package（推薦）。

**Answered by:** user

**Status:** answered

---

## 4. Confirmed Facts

- `CL-LLM-001`（LLM 設定 class）拆分為兩個 class：`CL-LLM-001`（LLMConfigurationService：
  設定讀寫、save/test-connection，對應 `DC-LLM-001`/`DC-LLM-002`）與 `CL-LLM-002`
  （LLMConnectionMonitor：runtime connection state 唯讀觀察，對應 `DC-LLM-003`）。
- `FN-LLM-001`（`save_llm_configuration`）與 `FN-LLM-002`（`test_llm_connection`）都歸屬
  `CL-LLM-001`。
- LLM 設定 structure 不新增獨立 package，納入既有 `PK-BE-003`（service）與 `PK-BE-004`
  （adapter）package 範圍內。

---

## 5. Remaining Unknowns

- 無。兩個訪談問題皆已由使用者確認，`css-b01` 草稿已同步更新反映本次決策。

---

## 6. Outcome

> What can happen next?

**Result:** ready_for_boundary

`css-b01-llm-connection-model-configuration.md` 已依本次訪談結果更新（新增 `CL-LLM-002`，
`CL-LLM-001` 範圍收斂為設定讀寫與 save/test-connection），仍為 `draft` 狀態。下一步：人類
確認並將 `css-b01` 標記為 `confirmed`，再執行 `/adc-generate css`。

---

## 7. Notes

本次訪談在既有草稿 Boundary（由 `/adc-plan css` 產生）之上進行澄清，未變更 Objective、CAS
或 CIS。所有變更已同步套用到
`docs/workflow/boundaries/css-b01-llm-connection-model-configuration.md`。
