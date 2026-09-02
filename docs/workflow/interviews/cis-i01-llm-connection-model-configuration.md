---
meta:
  type: interview
  id: "cis-i01-llm-connection-model-configuration"
  title: "CIS Boundary Clarification — LLM Connection And Model Configuration"
  category: "interview-cis"
  target: "boundary"
  requirements_baseline: "srs"
  track: "requirement"
  status: "clarified"
  source: "boundary review"
  author: human user
  generate: AI Model
  created: "2026-08-31"
  updated: "2026-08-31"
  owner_role: "implementation-analyst"
refs:
  target: "docs/workflow/boundaries/cis-b01-llm-connection-model-configuration.md"
  boundary: "docs/workflow/boundaries/cis-b01-llm-connection-model-configuration.md"
  primary: "docs/workflow/boundaries/cis-b01-llm-connection-model-configuration.md"
  related:
    - "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/workflow/boundaries/cis-b00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/interviews/sds-i01-llm-connection-model-configuration.md"
    - "docs/workflow/interviews/cas-i01-llm-connection-model-configuration.md"
relations:
  supersedes: []
  superseded_by: null
---

# Interview: CIS Boundary Clarification — LLM Connection And Model Configuration

---

## 1. Goal Of This Interview

> What uncertainty is this interview trying to remove?

`/adc-plan cis` 為 Objective `o01-llm-connection-model-configuration` 產生了草稿 Boundary
`cis-b01-llm-connection-model-configuration`。草稿中有兩個 guidance 結構決策需要在
`/adc-generate cis` 之前由人類確認：(1) save/test-connection 分離與 LLM-dependent workflow
blocking 要合併成一個 `DC-LLM-002`，還是拆成兩個獨立 guidance item（比照 SDS/CAS 層
`SDS-FLOW-006`/`SDS-FLOW-007`、`CAS-CON-006`/`CAS-CON-007` 的獨立劃分）；(2) `DC-SEARCH-002`
與 `DC-FEEDBACK-001` 是否需要因為引用的 `CAS-INT-002` 新增了 trace 層次的註記而做延伸。

---

## 2. Context

> What does the interviewer need to know before asking questions?

* CIS 的 change-impact 來源是 `sds-b01`/`cas-b01` 兩個上游 Boundary 各自變更的 Trace ID。
  `sds-b01` 新增 `SDS-CMP-010`、`SDS-FLOW-006`、`SDS-FLOW-007`、`SDS-INT-005`、`SDS-OPS-003`，
  並延伸 `SDS-OPS-001`/`SDS-XCUT-001`；`cas-b01` 新增 `CAS-MOD-008`、`CAS-CON-006`、
  `CAS-CON-007`、`CAS-INT-005`，並延伸 `CAS-ARCH-001`/`CAS-INT-002`/`CAS-ASSURE-001`。
* SDS/CAS 層已將 save/test-connection（`SDS-FLOW-006`）與 blocking（`SDS-FLOW-007`/
  `CAS-CON-007`）劃分為兩個獨立 Trace ID，理由是 blocking 判定基礎橫跨 file ingestion 與
  consultation 兩個既有 module，而 save/test-connection 只涉及 LLM 設定本身的操作行為。
* 既有 `docs/specs/cis.md`（v0.1.1，`confirmed`）的 `DC-SEARCH-002`（retrieval/answer
  assembly）與 `DC-FEEDBACK-001`（feedback/AI self-evaluation）都在 TRACE 欄位引用
  `CAS-INT-002`（AI adapter contract）。`cas-b01` 對 `CAS-INT-002` 的延伸只新增了
  `CON-LLM-001` trace 與「與 `CAS-INT-005` 範圍分工」的註記，未變更其 runtime-call-only 的
  原有語意。

---

## 3. Questions And Answers

### Q1: DC-LLM-002（save/test-connection + blocking）合併 vs 拆分

**Question:** 草稿將 save/test-connection 分離與 LLM-dependent workflow blocking 合併成一個
`DC-LLM-002`。Blocking 判定基礎橫跨 file ingestion 與 consultation 兩個 module，與它相關的
`CAS-CON-007`/`SDS-FLOW-007` 在 SDS/CAS 層都是獨立項目。CIS 層要保持合併，還是也拆成獨立的
guidance item？

**Recommendation:** 保持合併。

**Rationale:** Save/test-connection 與 blocking 在實作概念上相關度高（都是關於「這組設定是否
可用」的 conceptual guidance），CIS 層不需要跟隨 SDS/CAS 層的每一個拆分粒度——CIS 的角色是
說明如何在架構護欄內實作，而非鏡射 SDS/CAS 的 Trace ID 結構。合併仍能完整追溯到
`SDS-FLOW-006`/`SDS-FLOW-007` 與 `CAS-CON-007`。

**Impact Assessment:** 合併減少一個 Trace ID，guidance 內容會同時涵蓋兩個概念但仍可分段落
說明。拆分會多一個 Trace ID（`DC-LLM-003`，原 observability 項目後移為 `DC-LLM-004`），但
與 SDS/CAS 層粒度完全一致，未來 CSS/source 階段對應時路徑更直接。

**Answer:** 保持合併。

**Answered by:** user

**Status:** answered

---

### Q2: DC-SEARCH-002／DC-FEEDBACK-001 是否需要延伸

**Question:** 草稿規劃對 `DC-SEARCH-002`（retrieval/answer assembly）與 `DC-FEEDBACK-001`
（feedback/self-evaluation）做微小延伸，因為它們引用的 `CAS-INT-002` 因 `cas-b01` 而新增了
`CON-LLM-001` trace 與 `CAS-INT-005` 分工註記。但這個變更對 retrieval/feedback 的實際行為
沒有影響，只是 trace 層次的註記。要真的延伸這兩個 item，還是略過不改？

**Recommendation:** 略過不改。

**Rationale:** 這兩個 item 的 conceptual guidance 本身不受 multi-provider 擴充影響——它們描述
的是「如何使用 AI adapter 產生答案/評分」，與 adapter 背後是單一或多個 provider 無關。若僅
因為上游 Trace ID 多了一個註記就修改內容，容易造成無意義的文字變動，且不影響 Trace 完整性
（`CAS-INT-002` 本身仍完整保留，`DC-SEARCH-002`/`DC-FEEDBACK-001` 對它的既有引用不受影響）。

**Impact Assessment:** 略過不改：`docs/specs/cis.md` 這兩個既有 item 保持原樣，`cis-b01`
Expected Output 只列出真正需要延伸的三個 item（`DC-FOUND-002`、`DC-AUTH-001`、
`DC-OPS-001`）。仍延伸：會在兩個 item 中加入近乎重複的一句話，增加維護負擔但不增加實質
資訊。

**Answer:** 略過不改。

**Answered by:** user

**Status:** answered

---

## 4. Confirmed Facts

- `DC-LLM-002`（save/test-connection 分離 + LLM-dependent workflow blocking）維持合併為
  單一 guidance item，不比照 SDS/CAS 層拆分成獨立項目。
- `DC-SEARCH-002` 與 `DC-FEEDBACK-001` 不因 `CAS-INT-002` 的 trace 層次延伸而修改內容。
- `cis-b01` 最終延伸範圍收斂為 3 個既有 item：`DC-FOUND-002`、`DC-AUTH-001`、`DC-OPS-001`。
- 新增 3 個 Trace ID 維持不變：`DC-LLM-001`、`DC-LLM-002`、`DC-LLM-003`。

---

## 5. Remaining Unknowns

- 無。兩個訪談問題皆已由使用者確認，`cis-b01` 草稿已同步更新反映本次決策。

---

## 6. Outcome

> What can happen next?

**Result:** ready_for_boundary

`cis-b01-llm-connection-model-configuration.md` 已依本次訪談結果更新（移除
`DC-SEARCH-002`/`DC-FEEDBACK-001` 的延伸規劃），仍為 `draft` 狀態。下一步：人類確認並將
`cis-b01` 標記為 `confirmed`，再執行 `/adc-generate cis`。

---

## 7. Notes

本次訪談在既有草稿 Boundary（由 `/adc-plan cis` 產生）之上進行澄清，未變更 Objective、SDS
或 CAS。所有變更已同步套用到
`docs/workflow/boundaries/cis-b01-llm-connection-model-configuration.md`。
