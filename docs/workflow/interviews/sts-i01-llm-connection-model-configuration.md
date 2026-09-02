---
meta:
  type: interview
  id: "sts-i01-llm-connection-model-configuration"
  title: "STS Boundary Clarification — LLM Connection And Model Configuration"
  category: "interview-sts"
  target: "boundary"
  requirements_baseline: "srs"
  track: "requirement"
  status: "clarified"
  source: "boundary review"
  author: human user
  generate: AI Model
  created: "2026-08-31"
  updated: "2026-08-31"
  owner_role: "test-analyst"
refs:
  target: "docs/workflow/boundaries/sts-b01-llm-connection-model-configuration.md"
  boundary: "docs/workflow/boundaries/sts-b01-llm-connection-model-configuration.md"
  primary: "docs/workflow/boundaries/sts-b01-llm-connection-model-configuration.md"
  related:
    - "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
    - "docs/workflow/boundaries/sts-b00-software-issue-assistant-product-baseline.md"
relations:
  supersedes: []
  superseded_by: null
---

# Interview: STS Boundary Clarification — LLM Connection And Model Configuration

---

## 1. Goal Of This Interview

> What uncertainty is this interview trying to remove?

`/adc-plan sts` 為 Objective `o01-llm-connection-model-configuration` 產生了草稿 Boundary
`sts-b01-llm-connection-model-configuration`。訪談檢視草稿的 test case 覆蓋度是否與既有
`sts-b00` 基線慣例一致，特別是每個 CSS structural item 是否都有對應層級的測試覆蓋。

---

## 2. Context

> What does the interviewer need to know before asking questions?

* 既有 `docs/specs/sts.md`（v0.1.1，`confirmed`）的慣例：每個 domain 的 CSS class（如
  `AuthSessionService`、`FileLifecycleService`、`ConsultationService`、
  `FeedbackEnrichmentService`）都至少有一個對應的 unit test case，驗證其 isolation-level
  行為，再由 integration/E2E test case 驗證跨元件整合與完整 workflow。
* `docs/specs/css.md` v0.2.0（`confirmed`）的 `css-b01` 範圍新增了兩個 class：
  `CL-LLM-001`（LLMConfigurationService）與 `CL-LLM-002`（LLMConnectionMonitor），是
  `cas-i01`/`css-i01` 訪談確認的責任分離結果。
* `sts-b01` 草稿為 `CL-LLM-001` 規劃了 2 個 unit test（`STS-TC-UNIT-007`/`008`）與 2 個
  integration test（`STS-TC-INT-009`/`010`），但 `CL-LLM-002` 只規劃了 1 個 integration
  test（`STS-TC-INT-011`），沒有對應的 unit test，與既有慣例不一致。

---

## 3. Questions And Answers

### Q1: CL-LLM-002 是否需要專屬 unit test

**Question:** 草稿為 `CL-LLM-001` 建立了 2 個 unit test 加 2 個 integration test，但
`CL-LLM-002`（LLMConnectionMonitor）只有 1 個 integration test，沒有對應的 unit test。與
既有基線慣例（每個 CSS class 都有至少一個 unit test）不一致。要新增一個專屬 unit test 單獨
驗證 `CL-LLM-002` 的孤立行為，還是只保留 integration 層測試即可？

**Recommendation:** 新增專屬 unit test。

**Rationale:** 與既有 `sts.md` 的慣例一致（每個 CSS class 至少有一個 unit test），且
`CL-LLM-002` 雖然責任較輕（唯讀觀察），但仍然是獨立的 structural class，其 isolation-level
行為（連線結果如何被正確記錄、不回傳 secret 明文）值得單獨驗證，不應只依賴 integration
層測試覆蓋。

**Impact Assessment:** 新增 unit test 會多一個 Trace ID（`STS-TC-UNIT-009`），但維持與既有
基線的一致性，且未來 implementation/testing 階段可以先驗證 isolation-level 行為，再驗證
整合行為，降低除錯成本。若只保留 integration 層測試，`CL-LLM-002` 會是目前唯一沒有 unit
test 覆蓋的 CSS class，造成基線不一致。

**Answer:** 新增專屬 unit test。

**Answered by:** user

**Status:** answered

---

## 4. Confirmed Facts

- 新增 `STS-TC-UNIT-009`，驗證 `CL-LLM-002`（LLMConnectionMonitor）runtime connection
  state 記錄的 isolation-level 行為，追溯 `FR-LLM-007`、`NFR-LLM-001`、`SDS-OPS-003`、
  `CAS-ASSURE-001`、`DC-LLM-003`、`CL-LLM-002`。
- `sts-b01` 最終新增 Trace ID 數量從 7 個增加為 8 個（3 unit + 3 integration + 2 E2E）。
- 既有的 1 個延伸項目（`STS-TC-INT-007`）維持不變。

---

## 5. Remaining Unknowns

- 無。訪談問題已由使用者確認，`sts-b01` 草稿已同步更新反映本次決策。

---

## 6. Outcome

> What can happen next?

**Result:** ready_for_boundary

`sts-b01-llm-connection-model-configuration.md` 已依本次訪談結果更新（新增
`STS-TC-UNIT-009`），仍為 `draft` 狀態。下一步：人類確認並將 `sts-b01` 標記為
`confirmed`，再執行 `/adc-generate sts`。

---

## 7. Notes

本次訪談在既有草稿 Boundary（由 `/adc-plan sts` 產生）之上進行澄清，未變更 Objective 或
任何上游 specification。所有變更已同步套用到
`docs/workflow/boundaries/sts-b01-llm-connection-model-configuration.md`。
