---
meta:
  type: interview
  id: "sds-i01-llm-connection-model-configuration"
  title: "SDS Boundary Clarification — LLM Connection And Model Configuration"
  category: "interview-sds"
  target: "boundary"
  requirements_baseline: "srs"
  track: "requirement"
  status: "clarified"
  source: "boundary review"
  author: human user
  generate: AI Model
  created: "2026-08-31"
  updated: "2026-08-31"
  owner_role: "system-designer"
refs:
  target: "docs/workflow/boundaries/sds-b01-llm-connection-model-configuration.md"
  boundary: "docs/workflow/boundaries/sds-b01-llm-connection-model-configuration.md"
  primary: "docs/workflow/boundaries/sds-b01-llm-connection-model-configuration.md"
  related:
    - "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
    - "docs/specs/srs.md"
    - "docs/workflow/boundaries/srs-b01-llm-connection-model-configuration.md"
    - "docs/specs/sds.md"
    - "docs/workflow/boundaries/sds-b00-software-issue-assistant-product-baseline.md"
relations:
  supersedes: []
  superseded_by: null
---

# Interview: SDS Boundary Clarification — LLM Connection And Model Configuration

---

## 1. Goal Of This Interview

> What uncertainty is this interview trying to remove?

`/adc-plan sds` 為 Objective `o01-llm-connection-model-configuration` 產生了草稿 Boundary
`sds-b01-llm-connection-model-configuration`。草稿中有三個設計決策需要在 `/adc-generate sds`
之前由人類確認：(1) 新的 LLM admin configuration 行為要合併進既有 `SDS-INT-003`（AI service
adapter interface）還是獨立成新 item；(2) LLM-dependent workflow blocking 行為要獨立成新
flow item 還是折疊進既有 upload/search flow；(3) SDS 修訂後 `refs.objective` 主值要維持
`o00` 還是改為 `o01`。

---

## 2. Context

> What does the interviewer need to know before asking questions?

* `docs/specs/srs.md` v0.2.0（`confirmed`）已包含 `srs-b01` 範圍的 12 個 Trace ID
  （`FR-LLM-001`–`009`、`NFR-LLM-001`、`BA-LLM-001`、`CON-LLM-001`），涵蓋 admin-only LLM
  provider/model 設定、`.env` secret 讀取、save/test connection 分離、runtime connection
  state log 與 LLM-dependent workflow blocking。
* 既有 `docs/specs/sds.md`（v0.1.0，`confirmed`）由 `sds-b00` 治理，`SDS-INT-003`（AI
  service adapter interface）描述 field extraction、答案生成、embedding、self-evaluation 等
  runtime AI 呼叫；`SDS-FLOW-002`/`SDS-FLOW-003` 分別描述 upload 與 search 流程；
  `SDS-OPS-001` 描述 self-hosted local-first operational design，其中提及「OpenAI API
  adapter」。
* `srs-b01` 已示範一種調和模式：延伸既有 `srs-b00` 擁有的 umbrella item（`CON-STACK-001`）
  而非另立新 Trace ID，本次訪談需決定 SDS 端是否採相同模式，或在語意差異較大時改採獨立 item。

---

## 3. Questions And Answers

### Q1: SDS-INT-003 延伸 vs 新增獨立 interface item

**Question:** LLM provider/model 設定屬於 admin 設定行為（讀取 `.env` secret、save/test
connection、管理 model list），與既有 `SDS-INT-003` 描述的 runtime AI 呼叫（field
extraction、答案生成、embedding、self-evaluation）語意不完全相同。應延伸既有
`SDS-INT-003`，還是新增獨立 interface item？

**Recommendation:** 延伸既有 `SDS-INT-003`。

**Rationale:** 設定最終仍是驅動同一個 AI adapter 的行為，不新增介面數量可降低 SDS
複雜度，且與 `srs-b01` 對 `CON-STACK-001` 的調和作法一致。

**Impact Assessment:** 若延伸，`SDS-INT-003` 的 Trace 對應會同時涵蓋 runtime 呼叫與
admin 設定兩種生命週期，後續 CAS/CIS 需要在同一 item 下拆分兩種關注點。若獨立成新
item，`sds-b01` 需新增一個 Trace ID（`SDS-INT-005`），但語意邊界更清楚，且不影響
`sds-b00` 既有內容。

**Answer:** 新增獨立 interface item（`SDS-INT-005`），與既有 `SDS-INT-003` 分開，因為
admin 設定與 runtime AI 呼叫的生命週期與呼叫時機不同，合併會混淆兩種行為。

**Answered by:** user

**Status:** answered

---

### Q2: SDS-FLOW-007（blocking flow）獨立 vs 折疊進既有 flow

**Question:** LLM-dependent workflow blocked/unblocked 行為要獨立成一個新 flow item，還是
折疊進既有 `SDS-FLOW-002`（upload）與 `SDS-FLOW-003`（search）的前置條件敘述？

**Recommendation:** 維持獨立 `SDS-FLOW-007`。

**Rationale:** Blocking 判定基礎（active provider/model、`.env` secret 可讀性、runtime
connection state）橫跨多個既有 flow，獨立成一個 flow item 可避免在 `SDS-FLOW-002`/
`SDS-FLOW-003` 重複描述同一組判定邏輯，且未來 CAS/CIS 處理阻擋邏輯時有單一可追溯來源。

**Impact Assessment:** 獨立 flow 需新增一個 Trace ID，但降低重複與未來修改成本。折疊進既有
flow 則不新增 ID，但兩個既有 flow 的描述會分別包含相同的阻擋判定邏輯，維護時需同步修改兩處。

**Answer:** 維持獨立 `SDS-FLOW-007`。

**Answered by:** user

**Status:** answered

---

### Q3: refs.objective 主值

**Question:** `docs/specs/sds.md` 修訂後，`refs.objective` 主值要維持 `o00`（比照
`docs/specs/srs.md` 的既有作法），還是改為 `o01`？

**Recommendation:** 維持 `o00` 為主值。

**Rationale:** `docs/specs/srs.md` 已建立先例：`refs.objective` 保留 `o00`（原始產品基線
Objective），`o01` 與其上游透過 `refs.upstream`/`refs.related` 額外納入。`.adc/skills/
generate/srs.md` 的規則明確要求「不取代 Objective」，SDS 應採相同慣例以維持一致性。

**Impact Assessment:** 維持 `o00` 為主值不影響追溯性，因為 `o01` 仍完整記錄於
`refs.upstream`。若改為 `o01`，則需要額外處理 `o00` 範圍內容（`sds-b00` 擁有的 item）
在 refs 中如何呈現，增加不必要的複雜度。

**Answer:** 維持 `o00` 為主值。

**Answered by:** user

**Status:** answered

---

## 4. Confirmed Facts

- LLM admin configuration adapter 與既有 `SDS-INT-003`（runtime AI service adapter）分開
  描述，新增獨立 Trace ID `SDS-INT-005`。
- LLM-dependent workflow blocking 行為維持獨立 `SDS-FLOW-007`，不折疊進既有
  `SDS-FLOW-002`/`SDS-FLOW-003`。
- `docs/specs/sds.md` 修訂後 `refs.objective` 主值維持 `o00`，`o01` 與其上游透過
  `refs.upstream`/`refs.related` 納入，比照 `docs/specs/srs.md` 的既有作法。
- `sds-b01` 預期 Trace ID 更新為：新增 `SDS-CMP-010`、`SDS-FLOW-006`、`SDS-FLOW-007`、
  `SDS-INT-005`、`SDS-OPS-003`；延伸既有 `SDS-OPS-001`、`SDS-XCUT-001`（`SDS-INT-003`
  改為不延伸）。

---

## 5. Remaining Unknowns

- 無。三個訪談問題皆已由使用者確認，`sds-b01` 草稿已同步更新反映本次決策。

---

## 6. Outcome

> What can happen next?

**Result:** ready_for_boundary

`sds-b01-llm-connection-model-configuration.md` 已依本次訪談結果更新（`SDS-INT-005` 取代
對 `SDS-INT-003` 的延伸），仍為 `draft` 狀態。下一步：人類確認並將 `sds-b01` 標記為
`confirmed`，再執行 `/adc-generate sds`。

---

## 7. Notes

本次訪談在既有草稿 Boundary（由 `/adc-plan sds` 產生）之上進行澄清，未變更 Objective 或
SRS baseline。所有變更已同步套用到 `docs/workflow/boundaries/sds-b01-llm-connection-model-configuration.md`。
