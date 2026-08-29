---
meta:
  type: task
  id: "o00-t06-problem-trace-search-answer"
  title: "Problem Trace Search, Clarification, and Structured Answers"
  track: "requirement"
  status: "completed"
  complexity: "L"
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
  execution_boundary: "docs/workflow/boundaries/o00-t06-problem-trace-search-answer.md"
  evidence: "docs/workflow/evidence/o00-t06-problem-trace-search-answer.md"
  primary: "docs/specs/srs.md"
  related:
    - "docs/workflow/tasks/o00/plan.md"
    - "docs/design/issue_trace_chat.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t05-file-upload-management.md"
  supersedes: []
  superseded_by: null
---

# Task: Problem Trace 搜尋、澄清與結構化答案

> 這是一個 Implementation Task。它的 Execution Task Boundary 與
> `docs/workflow/boundaries/` 下所有 specification Boundary 是分開的。

---

## 1. 目的

實作 Problem Trace Search 頁面：問題輸入與多輪對話、不限輪數且可跳過的澄清、證據檢索、
附來源參照與缺失資訊標示的 15 欄位/三分類結構化答案組裝、四種答案狀態、信心度/相似度呈現、
可展開的內嵌 trace，以及完全無狀態的後端對話處理。任務完成後，使用者可以提出支援問題、
視需要經過澄清，並取得一個有可見信心度與可追溯來源的、以證據為基礎的結構化 Problem Trace
答案。

---

## 2. Boundary

### In Scope

* 附保留對話歷史的問題輸入與多輪對話 UI（`FR-SEARCH-001`）。
* 不限輪數且可跳過的澄清問題（`FR-SEARCH-002`）。
* 對已索引文件的相關度排序檢索（`FR-SEARCH-003`）。
* 附來源參照與缺失欄位標示的 15 欄位、三分類結構化答案（`FR-SEARCH-004`）。
* 答案狀態：`clarifying`、`answering`、`lowConfidence`、`no_results`（`FR-SEARCH-005`）。
* 附門檻的信心度百分比與逐 chunk 相似度呈現（`FR-SEARCH-006`）。
* 附展開/收合的內嵌 trace 顯示（`FR-SEARCH-007`）。
* 無狀態後端對話處理——前端維護上下文（`FR-SEARCH-008`）。

### Out of Scope

* 檔案上傳/擷取/索引本身（T05，已完成，本任務作為依賴消費它）。
* 答案評分、回饋、AI 自評與 New Issue 建立（T07）。

---

## 3. Must / Must Not

### Must

* 保持後端對一般對話無狀態——每個請求都必須攜帶足夠的前端提供上下文。
* 每個已填欄位的答案都要有檢索到的證據支持並附來源參照；缺失欄位需明確標示，而非填入
  未支援內容。
* 遵循 `docs/design/issue_trace_chat.html` 的對話、澄清、答案與 trace UI。

### Must Not

* 在後端持久化一般對話歷史（回饋/New Issue 的持久化不在本任務範圍——在 T07 實作）。
* 為了更快回答而跳過證據來源，產出未受支持的答案。

---

## 4. Inputs

| Artifact     | Source                                                                                              |
| ------------ | --------------------------------------------------------------------------------------------------- |
| SRS 需求     | `docs/specs/srs.md` §3.4（`FR-SEARCH-001`–`008`）、§4.3（`NFR-REL-001`）、§5（`BA-TRACE-001`）      |
| SDS 設計     | `docs/specs/sds.md`（`SDS-CMP-007`、`SDS-CMP-008`、`SDS-FLOW-003`、`SDS-XCUT-002`、`SDS-XCUT-003`） |
| CAS 護欄     | `docs/specs/cas.md`（`CAS-MOD-006`、`CAS-CON-004`、`CAS-INT-002`）                                  |
| CIS 指引     | `docs/specs/cis.md`（`DC-SEARCH-001`、`DC-SEARCH-002`）                                             |
| CSS 結構     | `docs/specs/css.md`（`CL-SEARCH-001`、`FN-SEARCH-001`）                                             |
| UI 設計規格  | `docs/design/issue_trace_chat.html`                                                                 |
| 依賴任務輸出 | `docs/workflow/tasks/o00/t05-file-upload-management.md`（已索引、可檢索的證據）                     |

---

## 5. Outputs

| Artifact                           | Path                                                                        |
| ---------------------------------- | --------------------------------------------------------------------------- |
| Consultation/answer service 原始碼 | `src/backend/app/services/`、`src/backend/app/domain/` 內，對應 CSS `CL-SEARCH-001` |
| Search/chat UI                     | `src/frontend/features/search/` 內                                          |
| 測試檔                             | 依未來 CSS 核准的測試佈局並置                                               |
| Execution Task Boundary            | `docs/workflow/boundaries/o00-t06-problem-trace-search-answer.md`           |
| Evidence                           | `docs/workflow/evidence/o00-t06-problem-trace-search-answer.md`             |

---

## 6. Acceptance Criteria

* [x] 使用者可以提交支援問題，並在 UI 中看到保留的對話歷史。
* [x] 當上下文不足時出現澄清問題（自由文字或快速選項）；使用者可以回答或跳過以進入檢索。
* [x] 檢索回傳相關度排序的證據 chunk，附來源標示。
* [x] 答案包含全部 15 個欄位，分組為 `Problem Profile`/`Cause & Scope`/`Resolution`；已填欄位
      引用來源；缺失欄位清楚標示。
* [x] UI 清楚區分 `clarifying`、`answering`、`lowConfidence`、`no_results` 狀態。
* [x] 信心度以 0–100% 呈現，附文字加視覺指示；平均相似度低於 0.6 時觸發可見的低信心度警告。
* [x] Trace 區塊（欄位、值、來源、信心度、相似度）在 chat 頁面內可展開/收合，符合
      `docs/design/issue_trace_chat.html`。
* [x] 沒有任何後端請求依賴伺服器端保存的先前對話狀態——每個請求都只用它自己攜帶的上下文
      獨立處理。

---

## 7. Test Plan

涵蓋 `docs/specs/sts.md` 的 `STS-TC-UNIT-005`（Problem Trace answer model）、`STS-TC-INT-004`
（consultation、retrieval、AI adapter 與 answer assembly integration），以及
`STS-TC-E2E-005`（Problem Trace search、clarification、answer 與 inline trace workflow）。

```
執行針對答案組裝欄位映射產生的 unit test；
執行針對 consultation -> retrieval -> AI adapter -> answer assembly 產生的 integration test；
執行針對完整 search -> clarification -> answer -> trace workflow 產生的 E2E test。
```

---

## 8. Notes

無。
