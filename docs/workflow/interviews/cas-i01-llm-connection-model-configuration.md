---
meta:
  type: interview
  id: "cas-i01-llm-connection-model-configuration"
  title: "CAS Boundary Clarification — LLM Connection And Model Configuration"
  category: "interview-cas"
  target: "boundary"
  requirements_baseline: "not_applicable"
  track: "requirement"
  status: "clarified"
  source: "boundary review"
  author: human user
  generate: AI Model
  created: "2026-08-31"
  updated: "2026-08-31"
  owner_role: "coding-architect"
refs:
  target: "docs/workflow/boundaries/cas-b01-llm-connection-model-configuration.md"
  boundary: "docs/workflow/boundaries/cas-b01-llm-connection-model-configuration.md"
  primary: "docs/workflow/boundaries/cas-b01-llm-connection-model-configuration.md"
  related:
    - "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
    - "docs/specs/cas.md"
    - "docs/workflow/boundaries/cas-b00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/interviews/sds-i01-llm-connection-model-configuration.md"
relations:
  supersedes: []
  superseded_by: null
---

# Interview: CAS Boundary Clarification — LLM Connection And Model Configuration

---

## 1. Goal Of This Interview

> What uncertainty is this interview trying to remove?

`/adc-plan cas` 為 Objective `o01-llm-connection-model-configuration` 產生了草稿 Boundary
`cas-b01-llm-connection-model-configuration`。草稿中有三個架構決策需要在 `/adc-generate cas`
之前由人類確認：(1) `CAS-MOD-008`（LLM 設定 module）要獨立成新 module 還是併入既有
`CAS-MOD-004`（identity/account/audit module）；(2) `CAS-INT-005`（LLM admin configuration
adapter contract）要獨立成新 interface item 還是併入既有 `CAS-INT-002`（AI adapter
contract）；(3) `CAS-CON-007`（LLM-dependent workflow blocking 架構約束）要獨立成新
constraint 還是折疊進既有 `CAS-MOD-005`/`CAS-MOD-006` 的 dependency 描述。

---

## 2. Context

> What does the interviewer need to know before asking questions?

* CAS 沒有上游 specification Boundary；`o01` 是本次修訂的唯一 change-impact 來源，
  `docs/specs/srs.md`/`docs/specs/sds.md`（含已 confirmed 的 `srs-b01`/`sds-b01`）僅作為
  related context。
* 既有 `docs/specs/cas.md`（v0.1.0，`confirmed`）由 `cas-b00` 治理：`CAS-MOD-004` 描述
  identity/account/audit module，涵蓋 user records、JWT session、role checks、audit event、
  SMTP-triggered notification；`CAS-INT-002` 描述 AI adapter contract（runtime 呼叫
  extraction/clarification/answer generation/embedding/self-evaluation）；`CAS-MOD-005`
  （file ingestion）與 `CAS-MOD-006`（consultation）分別描述各自模組的依賴。
* `docs/workflow/interviews/sds-i01-llm-connection-model-configuration.md` 已針對 SDS 層
  的對應決策（`SDS-INT-005` 獨立於 `SDS-INT-003`、`SDS-FLOW-007` 獨立）由使用者確認，本次
  訪談檢視 CAS 層是否採取一致的架構決策。

---

## 3. Questions And Answers

### Q1: CAS-MOD-008 獨立 module vs 併入 CAS-MOD-004

**Question:** LLM provider/model configuration module 要獨立成新 module，還是併入既有
`CAS-MOD-004`（identity, account, and audit module，目前已涵蓋 admin-triggered 操作）？

**Recommendation:** 獨立成新 module。

**Rationale:** LLM 設定的資料形態（provider/model 選擇、model list）與 identity/account 的
資料形態（user record、session、audit event）本質不同，獨立 module 可避免 `CAS-MOD-004`
變成過度膨脹的 admin 雜項模組，且方便未來 CIS/CSS 分別映射到不同實作模組。

**Impact Assessment:** 獨立需新增一個 Trace ID（`CAS-MOD-008`），但語意邊界清楚。併入則不
新增 ID，但 `CAS-MOD-004` 的描述會同時涵蓋身分/帳號與 LLM 設定兩組不同資料形態，增加後續
維護時誤判邊界的風險。

**Answer:** 獨立成新 module。

**Answered by:** user

**Status:** answered

---

### Q2: CAS-INT-005 獨立 interface item vs 併入 CAS-INT-002

**Question:** LLM admin configuration adapter contract 要獨立成新 interface item，還是併入
既有 `CAS-INT-002`（AI adapter contract，目前描述 runtime 呼叫）？

**Recommendation:** 獨立成新 item，與 `sds-b01` 一致。

**Rationale:** `docs/workflow/interviews/sds-i01-llm-connection-model-configuration.md` 已
確認 SDS 層的 `SDS-INT-005` 與 `SDS-INT-003` 分離，理由是 admin 設定與 runtime AI 呼叫的
生命週期與呼叫時機不同。CAS 作為 SDS 的下游架構護欄，若合併會與已確認的 SDS 層決策不一致，
造成後續 CIS/CSS 對應時的落差。

**Impact Assessment:** 獨立需新增一個 Trace ID（`CAS-INT-005`），但與 SDS 層決策保持一致，
降低跨層次追溯的複雜度。併入則不新增 ID，但會與 `sds-b01` 已確認的介面分離決策衝突。

**Answer:** 獨立成新 item，與 `sds-b01` 一致。

**Answered by:** user

**Status:** answered

---

### Q3: CAS-CON-007 獨立 constraint vs 折疊進既有 module 描述

**Question:** LLM-dependent workflow blocking 架構約束要獨立成新 constraint，還是折疊進
`CAS-MOD-005`（file ingestion）與 `CAS-MOD-006`（consultation）的 dependency 描述？

**Recommendation:** 獨立成新 constraint，與 `sds-b01` 一致。

**Rationale:** Blocking 判定基礎（active provider/model、secret 可讀性、runtime connection
state）橫跨多個既有 module，獨立成一個 constraint 可避免在 `CAS-MOD-005`/`CAS-MOD-006`
重複描述同一組判定邏輯，且與 SDS 層已確認的 `SDS-FLOW-007` 獨立決策保持一致。

**Impact Assessment:** 獨立需新增一個 Trace ID（`CAS-CON-007`），但降低重複與未來修改成本，
並維持與 SDS 層的追溯一致性。折疊進既有 module 描述則不新增 ID，但兩個 module 的描述會
分別包含相同的阻擋判定邏輯。

**Answer:** 獨立成新 constraint，與 `sds-b01` 一致。

**Answered by:** user

**Status:** answered

---

## 4. Confirmed Facts

- `CAS-MOD-008`（LLM provider/model configuration module）獨立成新 module，不併入既有
  `CAS-MOD-004`。
- `CAS-INT-005`（LLM admin configuration adapter contract）獨立成新 interface item，不併入
  既有 `CAS-INT-002`，與 `sds-b01`/`sds-i01` 的 `SDS-INT-005`/`SDS-INT-003` 分離決策一致。
- `CAS-CON-007`（LLM-dependent workflow blocking 架構約束）獨立成新 constraint，不折疊進
  `CAS-MOD-005`/`CAS-MOD-006` 的 dependency 描述，與 `sds-b01` 的 `SDS-FLOW-007` 獨立決策
  一致。
- `cas-b01` 草稿中原本規劃的 4 個新 Trace ID（`CAS-MOD-008`、`CAS-CON-006`、`CAS-CON-007`、
  `CAS-INT-005`）與 3 個延伸項目（`CAS-ARCH-001`、`CAS-INT-002`、`CAS-ASSURE-001`）不需
  調整，已完全反映本次訪談的確認結果。

---

## 5. Remaining Unknowns

- 無。三個訪談問題皆已由使用者確認，且與草稿 Boundary 的原始規劃一致，無需修改
  `cas-b01-llm-connection-model-configuration.md`。

---

## 6. Outcome

> What can happen next?

**Result:** ready_for_boundary

`cas-b01-llm-connection-model-configuration.md` 的架構決策已由本次訪談確認，內容與草稿
完全一致，仍為 `draft` 狀態。下一步：人類確認並將 `cas-b01` 標記為 `confirmed`，再執行
`/adc-generate cas`。

---

## 7. Notes

本次訪談在既有草稿 Boundary（由 `/adc-plan cas` 產生）之上進行澄清，未變更 Objective 或
CAS baseline。三個問題的答案均與草稿原始規劃一致，因此未對
`docs/workflow/boundaries/cas-b01-llm-connection-model-configuration.md` 做任何修改。
