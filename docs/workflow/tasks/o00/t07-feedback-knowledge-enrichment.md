---
meta:
  type: task
  id: "o00-t07-feedback-knowledge-enrichment"
  title: "Feedback, AI Self-Evaluation, and New Issue Enrichment"
  track: "requirement"
  status: "completed"
  complexity: "M"
  estimated_duration: "尚未估算——目前為 planning phase"
  source: "srs + sds + cas + cis + css + sts"
  author: human user
  generate: AI Model
  created: "2026-08-27"
  updated: "2026-08-29"
  owner_role: "delivery-planner"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/sts.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  execution_boundary: "docs/workflow/boundaries/o00-t07-feedback-knowledge-enrichment.md"
  evidence: "docs/workflow/evidence/o00-t07-feedback-knowledge-enrichment.md"
  primary: "docs/specs/srs.md"
  related:
    - "docs/workflow/tasks/o00/plan.md"
    - "docs/design/chat_history.html"
    - "docs/design/feedback_history.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t06-problem-trace-search-answer.md"
  supersedes: []
  superseded_by: null
---

# Task: 回饋、AI 自評與 New Issue 補充

> 這是一個 Implementation Task。它的 Execution Task Boundary 與
> `docs/workflow/boundaries/` 下所有 specification Boundary 是分開的。

---

## 1. 目的

實作答案評分（5 星半星輸入換算為 10 分制）、快速回饋標籤、選填評論、涵蓋五個維度的 AI 自評、
回饋持久化與 Chat History 分析、從答案建立 New Issue（捕捉 15 個 Problem Trace 欄位）、
建立確認，以及 Feedback History 瀏覽。任務完成後，使用者可以對答案評分並留言、看到 AI 自評
結果、在 Chat History 中檢視品質趨勢、把缺失資訊轉為 New Issue 讓其成為可檢索證據，並在
Feedback History 中瀏覽所有回饋/New Issue 記錄。

---

## 2. Boundary

### In Scope

* 5 星半星輸入並換算為 10 分制的答案評分（`FR-FEEDBACK-001`）。
* 可多選的快速回饋標籤（`FR-FEEDBACK-002`）。
* 選填的自由文字評論（`FR-FEEDBACK-003`）。
* 涵蓋 relevance/accuracy/completeness/traceability/actionability、各 0–10 分的 AI 自評
  （`FR-FEEDBACK-004`）。
* 回饋記錄持久化與 Chat History 分析（`FR-FEEDBACK-005`）。
* 附 15 欄位、三分類模型與連結證據的 New Issue 建立（`FR-FEEDBACK-006`）。
* 附 issue ID 的建立確認（`FR-FEEDBACK-007`）。
* 附篩選、統計摘要與記錄詳情的 Feedback History（`FR-FEEDBACK-008`）。

### Out of Scope

* 被評分/補充的答案本身（在 T06 產生，本任務作為依賴消費它）。
* 除了把已驗證的 New Issue 記錄交接給 T05 已建好的證據管線之外，不修改檔案擷取/索引本身。

---

## 3. Must / Must Not

### Must

* 在使用者選擇評分前，Submit Feedback 保持 disabled。
* 每次回饋提交都觸發 AI 自評，且即使自評失敗，仍保留可追溯的回饋狀態。
* New Issue 欄位限定為 15 個 Problem Trace 欄位，加上來源查詢、相關答案與連結證據——不得有
  `type`/`severity`/`status`/`source` 欄位。
* 遵循 `docs/design/chat_history.html` 與 `docs/design/feedback_history.html`。

### Must Not

* 引入超出已確認 15 欄位模型的 New Issue 欄位。
* 因 AI 自評失敗而阻擋或遺失使用者已提交的回饋。

---

## 4. Inputs

| Artifact     | Source                                                                                      |
| ------------ | ------------------------------------------------------------------------------------------- |
| SRS 需求     | `docs/specs/srs.md` §3.5（`FR-FEEDBACK-001`–`008`）、§5（`BA-FEEDBACK-001`）                |
| SDS 設計     | `docs/specs/sds.md`（`SDS-CMP-009`、`SDS-FLOW-004`）                                        |
| CAS 護欄     | `docs/specs/cas.md`（`CAS-MOD-007`）                                                        |
| CIS 指引     | `docs/specs/cis.md`（`DC-FEEDBACK-001`、`DC-FEEDBACK-002`）                                 |
| CSS 結構     | `docs/specs/css.md`（`CL-FEEDBACK-001`、`FN-FEEDBACK-001`）                                 |
| UI 設計規格  | `docs/design/chat_history.html`、`docs/design/feedback_history.html`                        |
| 依賴任務輸出 | `docs/workflow/tasks/o00/t06-problem-trace-search-answer.md`（已完成、可供評分/補充的答案） |

---

## 5. Outputs

| Artifact                                          | Path                                                                          |
| ------------------------------------------------- | ----------------------------------------------------------------------------- |
| Feedback/enrichment service 原始碼                | `src/backend/app/services/`、`src/backend/app/domain/` 內，對應 CSS `CL-FEEDBACK-001` |
| Feedback panel、Chat History、Feedback History UI | `src/frontend/features/feedback/` 內                                          |
| 測試檔                                            | 依未來 CSS 核准的測試佈局並置                                                 |
| Execution Task Boundary                           | `docs/workflow/boundaries/o00-t07-feedback-knowledge-enrichment.md`           |
| Evidence                                          | `docs/workflow/evidence/o00-t07-feedback-knowledge-enrichment.md`             |

---

## 6. Acceptance Criteria

* [x] 使用者選擇 5 星半星評分；換算為 10 分制；在選擇評分前 Submit 保持 disabled。
* [x] 使用者可以多選快速標籤並輸入選填評論。
* [x] 提交回饋會觸發五個維度的 AI 自評（各 0–10 分）；自評失敗仍保留可追溯的回饋記錄。
* [x] Chat History 顯示 10 分制平均評分、已評分對話數、低分對話、New Issues created 與維度趨勢，
      符合 `docs/design/chat_history.html`。
* [x] 使用者可以從答案建立 New Issue，捕捉來源查詢、相關答案、連結證據，且僅限 15 欄位、
      三分類模型。
* [x] New Issue 建立顯示附新 issue ID 的確認，並出現在 Feedback History。
* [x] Feedback History 支援篩選（creator、fields、status、search）、顯示統計摘要（open count、
      fields captured），並提供含 issue ID、文件類型與欄位覆蓋度的詳情面板，符合
      `docs/design/feedback_history.html`。

---

## 7. Test Plan

涵蓋 `docs/specs/sts.md` 的 `STS-TC-UNIT-006`（feedback rating 與 self-evaluation state）、
`STS-TC-INT-005`（feedback、AI self-evaluation 與 New Issue enrichment integration）、
`STS-TC-E2E-005`（與 T06 共用，本任務負責由搜尋衍生的部分），以及 `STS-TC-E2E-006`
（feedback、Chat History、New Issue 與 Feedback History workflow）。

```
執行針對評分換算與自評狀態產生的 unit test；
執行針對 feedback -> self-evaluation -> New Issue enrichment 產生的 integration test；
執行針對完整 feedback -> Chat History -> New Issue -> Feedback History workflow
產生的 E2E test。
```

---

## 8. Notes

New Issue 記錄會透過 T05 已建好的擷取/索引邊界成為可檢索的 `Issue` 型別證據；本任務只需要
把已驗證的記錄交接給該既有管線，不需要重建擷取/索引。
