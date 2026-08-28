---
meta:
  type: task-plan
  id: "o00-task-plan"
  title: "Implementation Task Plan: Software Issue Assistant Product Baseline"
  track: "requirement"
  status: "draft"
  author: human user
  generate: AI Model
  owner_role: "delivery-planner"
  created: "2026-08-27"
  updated: "2026-08-27"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "docs/specs/srs.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/sts.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  boundaries:
    - "docs/workflow/boundaries/srs-b00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/boundaries/sds-b00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/boundaries/cas-b00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/boundaries/cis-b00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/boundaries/css-b00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/boundaries/sts-b00-software-issue-assistant-product-baseline.md"
  related:
    - "docs/reports/review/review-srs-o00-software-issue-assistant-product-baseline.md"
    - "docs/reports/review/review-sds-o00-software-issue-assistant-product-baseline.md"
    - "docs/reports/review/review-cas-o00-software-issue-assistant-product-baseline.md"
    - "docs/reports/review/review-cis-o00-software-issue-assistant-product-baseline.md"
    - "docs/reports/review/review-css-o00-software-issue-assistant-product-baseline.md"
    - "docs/reports/review/review-sts-o00-software-issue-assistant-product-baseline.md"
relations:
  supersedes: []
  superseded_by: null
---

# 任務計畫：Software Issue Assistant Product Baseline

---

## 1. Objective 與已確認範圍

**Objective：** [o00-software-issue-assistant-product-baseline](../../../formulation/objectives/o00-software-issue-assistant-product-baseline.md)

交付 Software Issue Assistant 完整產品基線——Auth、Settings、Files、Search、Feedback——作為單一 implementation task set。階段拆分已依 Objective §3 Scope 與 `BA-SCOPE-001` 明確從 formulation 階段延後到本次 planning 步驟；本計畫依「可獨立驗證、使用者可驗收的功能」拆分，而非依 Trace ID、模組或檔案拆分。

Requirements baseline 是 consolidated `srs` route（[srs.md](../../../specs/srs.md)）。全部 59 個 SRS Trace ID、27 個 SDS Trace ID、20 個 CAS Trace ID、13 個 CIS Trace ID、20 個 CSS Trace ID 與 20 個 STS Trace ID 均已核准（見 front matter 的 Related review reports），並已分配到下方七個任務，詳見 §5 驗收覆蓋矩陣。

---

## 2. Goal、Specification、Boundary 與 Evidence 參照

| Artifact | Path | Status |
| -------- | ---- | ------ |
| Goal | `docs/formulation/goals/g00-product-goals-roadmap.md` | 已核准 |
| Intent | `docs/formulation/intents/i00-software-issue-assistant-product-baseline.md` | 已核准 |
| Objective | `docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md` | 已核准（尚未經人工確認——見 §7） |
| SRS + Boundary | `docs/specs/srs.md`, `docs/workflow/boundaries/srs-b00-...md` | 已核准 |
| SDS + Boundary | `docs/specs/sds.md`, `docs/workflow/boundaries/sds-b00-...md` | 已核准 |
| CAS + Boundary | `docs/specs/cas.md`, `docs/workflow/boundaries/cas-b00-...md` | 已核准 |
| CIS + Boundary | `docs/specs/cis.md`, `docs/workflow/boundaries/cis-b00-...md` | 已核准 |
| CSS + Boundary | `docs/specs/css.md`, `docs/workflow/boundaries/css-b00-...md` | 已核准 |
| STS + Boundary | `docs/specs/sts.md`, `docs/workflow/boundaries/sts-b00-...md` | 已核准 |
| Evidence | 尚無——執行階段每個任務會產生一份 `docs/workflow/evidence/o00-t{NN}-{slug}.md` | 尚未開始 |

---

## 3. 任務清單

| ID | Slug | 標題 | 複雜度 |
| -- | ---- | ---- | ------ |
| T01 | `foundation-infrastructure` | 基礎建設：application shell 與 infrastructure adapter | M |
| T02 | `authentication-access-control` | 身份驗證、工作階段與存取控制 | M |
| T03 | `admin-accounts-smtp` | 管理員帳號管理與 SMTP 通知 | M |
| T04 | `personal-settings` | 個人設定與偏好 | S |
| T05 | `file-upload-management` | 檔案上傳、Problem Trace 擷取與檔案管理 | L |
| T06 | `problem-trace-search-answer` | Problem Trace 搜尋、澄清與結構化答案 | L |
| T07 | `feedback-knowledge-enrichment` | 回饋、AI 自評與 New Issue 補充 | M |

每個任務的完整定義位於 `docs/workflow/tasks/o00/t{ID}-{slug}.md`。

---

## 4. 任務順序與依賴關係圖

```text
T01（基礎建設）
  -> T02（身份驗證）
       -> T03（管理員帳號 + SMTP）
       -> T04（個人設定）
       -> T05（檔案上傳與管理）
            -> T06（搜尋與答案）
                 -> T07（回饋與補充）
```

- **T01** 無任何依賴；建立後續每個任務都會用到的前後端 application shell 與 infrastructure adapter（SQLite、local file storage、ChromaDB、OpenAI API adapter、SMTP adapter）。
- **T02** 只依賴 T01（需要 API/identity 模組邊界與 persistence adapter 存在）。
- **T03** 與 **T04** 都只依賴 T02（帳號管理與個人設定都需要已驗證/已授權的身份，但彼此不互相依賴，也不依賴 Files/Search/Feedback）。T03 與 T04 可以任意順序執行，或平行執行。
- **T05** 依賴 T02（受保護的上傳存取）與 T01（storage/vector adapter）；不依賴 T03 或 T04。
- **T06** 依賴 T05——Search 需要來自 Files 的已索引、可檢索證據，consultation 與答案組裝才有意義（對應 Goal 文件中記錄的 FILES -> SEARCH 依賴）。
- **T07** 依賴 T06——Feedback 對 Problem Trace answer 評分並補充資料，New Issue 建立則源自一個已完成答案的上下文。

不存在循環依賴。沒有任何任務以佔位方式延後——上述每個依賴都是真實、已核准的上游 boundary。

---

## 5. 驗收覆蓋矩陣

每一列將一個任務對應到它負責涵蓋的、每份已核准規格的 Trace ID。此表把已核准的完整 specification graph 100% 分配到七個任務，沒有任何 Trace ID 未被分配。

| Task | SRS | SDS | CAS | CIS | CSS | STS |
| ---- | --- | --- | --- | --- | --- | --- |
| T01 | `FR-API-001`、`FR-DATA-001`、`CON-STACK-001`、`NFR-PORT-001`、`NFR-MAINT-001`（已記錄的例外，無對應測試） | `SDS-DES-001`、`SDS-DES-002`、`SDS-INT-001`、`SDS-INT-002`、`SDS-INT-003`、`SDS-OPS-001` | `CAS-ARCH-001`、`CAS-ARCH-002`、`CAS-ARCH-003`、`CAS-CON-001`、`CAS-CON-002` | `DC-FOUND-001`、`DC-FOUND-002` | `PK-FE-001`、`PK-BE-001`、`PK-BE-002`、`PK-BE-003`、`PK-BE-004`、`FL-FE-001`、`FL-BE-001`、`FL-BE-002`、`FL-BE-003`、`FL-BE-004` | `STS-TC-INT-007`、`STS-TC-INT-008` |
| T02 | `FR-AUTH-001` 至 `FR-AUTH-005`、`FR-AUTH-011`、`NFR-SEC-001`、`NFR-SEC-002` | `SDS-CMP-001`、`SDS-CMP-002`、`SDS-FLOW-001`、`SDS-XCUT-001` | `CAS-MOD-003`、`CAS-MOD-004`、`CAS-CON-003`、`CAS-INT-001` | `DC-AUTH-001` | `PK-BE-001`、`CL-AUTH-001`、`FN-AUTH-001`、`FL-BE-001` | `STS-TC-UNIT-001`、`STS-TC-UNIT-002`、`STS-TC-INT-001`、`STS-TC-E2E-001` |
| T03 | `FR-AUTH-006` 至 `FR-AUTH-010`、`NFR-SEC-002` | `SDS-CMP-003`、`SDS-INT-004`、`SDS-ERR-001` | `CAS-MOD-004`、`CAS-INT-003`、`CAS-CON-005` | `DC-AUTH-002` | `PK-BE-004`、`FL-BE-004` | `STS-TC-INT-002`、`STS-TC-E2E-002` |
| T04 | `FR-SETTINGS-001` 至 `FR-SETTINGS-007`、`NFR-USE-002` | `SDS-CMP-004`、`SDS-XCUT-004` | `CAS-MOD-001`、`CAS-MOD-002` | `DC-SETTINGS-001` | `PK-FE-002`、`FL-FE-002`、`PK-BE-003` | `STS-TC-UNIT-003`、`STS-TC-E2E-003` |
| T05 | `FR-FILES-001` 至 `FR-FILES-008`、`NFR-PERF-001`、`NFR-USE-001`、`CON-DATA-001` | `SDS-CMP-005`、`SDS-CMP-006`、`SDS-FLOW-002`、`SDS-FLOW-005`、`SDS-OPS-002` | `CAS-MOD-005`、`CAS-CON-005`、`CAS-INT-004`、`CAS-ASSURE-001` | `DC-FILE-001`、`DC-FILE-002`、`DC-OPS-001` | `CL-FILES-001`、`FN-FILES-001` | `STS-TC-UNIT-004`、`STS-TC-INT-003`、`STS-TC-INT-006`、`STS-TC-E2E-004` |
| T06 | `FR-SEARCH-001` 至 `FR-SEARCH-008`、`NFR-REL-001`、`BA-TRACE-001` | `SDS-CMP-007`、`SDS-CMP-008`、`SDS-FLOW-003`、`SDS-XCUT-002`、`SDS-XCUT-003` | `CAS-MOD-006`、`CAS-CON-004`、`CAS-INT-002` | `DC-SEARCH-001`、`DC-SEARCH-002` | `CL-SEARCH-001`、`FN-SEARCH-001` | `STS-TC-UNIT-005`、`STS-TC-INT-004` |
| T07 | `FR-FEEDBACK-001` 至 `FR-FEEDBACK-008`、`BA-FEEDBACK-001` | `SDS-CMP-009`、`SDS-FLOW-004` | `CAS-MOD-007` | `DC-FEEDBACK-001`、`DC-FEEDBACK-002` | `CL-FEEDBACK-001`、`FN-FEEDBACK-001` | `STS-TC-UNIT-006`、`STS-TC-INT-005`、`STS-TC-E2E-005`、`STS-TC-E2E-006` |
| 跨任務共用 | `FR-UI-001`、`CON-UI-001` | — | — | `DC-UI-001` | — | — |

`FR-UI-001`、`CON-UI-001`（UI 設計契約）與 `DC-UI-001`（UI 狀態/無障礙 conceptual guidance）適用於每個有 UI 介面的任務（T02–T07）；每個任務自己的檔案另外列出必須遵循的具體 `docs/design/*.html` 畫面，因此上方每一列不重複列出，以避免重複。

`BA-SCOPE-001`（完整基線交付範圍政策）與 `NFR-MAINT-001`（規格鏈可追溯性政策）都是分別在 SDS 與 STS 訪談中確認的已記錄、不可測試例外；它們由本計畫本身的完整基線範圍（§1）以及既有 review report 的 trace-ID 交叉檢查滿足，而非由任何任務的可執行驗收條件滿足。

---

## 6. 執行約束與任務層級交接規則

* 每個任務都執行完整鏈路：產生其 Execution Task Boundary（已依每個任務草擬，見 `.adc/skills/plan/task.md` §6.3）、產生原始碼、產生測試碼、執行測試，並產出一份 evidence 檔於 `docs/workflow/evidence/o00-t{NN}-{slug}.md`。
* 任務開始前，其 `relations.depends_on` 所列的所有任務都必須已 `completed`。
* 任務的 Execution Task Boundary 只控制該任務自己的原始碼、測試碼、設定與 evidence；絕不能用來修訂 specification Boundary。
* UI 相關任務（T02–T07）必須把適用的 `docs/design/*.html` 畫面與 `docs/design/ui-components.md` 狀態轉換成該任務的 Acceptance Criteria；共用元件必須同時遵循 `docs/design/ui-components.md`（規格文字）與 `docs/design/components.html`（其視覺對照版共用元件目錄），兩者由 T01 建立的共用元件基礎供後續任務引用。
* `docs/design/App.html` 是設計資料夾的導覽索引頁（連結到其他所有設計畫面），不是產品本身要實作的畫面，刻意不分配到任何任務，與 SRS/Objective/Boundary 的 `refs.related` 排除方式一致。
* 任何任務都不得引入 CAS/CIS/CSS 尚未確認的依賴、endpoint、schema 或技術選擇；任何尚未在那裡決定的事項，必須在該任務上提出為 blocker，而不是在執行期間臨時決定。
* Repository source layout、dependency manifests 與 framework bootstrapping 目前尚未存在（CAS/CIS/CSS/STS 訪談中已確認為非阻擋性 scaffold gap）；T01 是第一個建立這些內容的任務。

---

## 7. 未解決問題或明確的規劃阻擋項

* Objective（`o00-software-issue-assistant-product-baseline`）自身的 front matter 仍標示為 `status: draft`，其 §7 Confirmation 章節也寫著「Not confirmed yet」。依 `.adc/skills/plan/task.md` 與 Delivery Planner 角色規則，在穩定、已完整審查的 specification chain 上，任務**規劃**可以進行，但任何任務的**執行**在 Objective 取得明確人工確認前不應開始。此處記錄為執行開始前的阻擋項，而非規劃階段的阻擋項。
* 沒有其他阻擋項。全部六份規格與其 Boundary 皆為 `approved`，且其 100% 的 Trace ID 都已分配到上方任務。
