# Goal: 問答對話

**ID:** g04-issue-trace-conversation
**Track:** requirement
**Date:** 2026-07-29
**Status:** confirmed
**Roadmap Ref:** `.devflow/goal/roadmap.md`
**Interview Ref:** `.devflow/interview/q04-issue-trace-conversation.md`

---

## 1. Purpose

建立 Software Issue Assistant 的第四個功能版本基線：使用者可以在 Issue Trace Search 中提出支援問題，系統能在必要時澄清，並回傳具有結構化欄位、證據引用與可追溯來源的答案。此 goal 對應 roadmap `v4`，重構自舊 `g1` 到 `g3` 中與搜尋、問答、問題判定、澄清與答案呈現相關的內容，且明確不包含回饋能力。

---

## 2. Scope

### Covers

* 使用者問題輸入與對話式互動。
* 查詢不足時的澄清問題。
* 前端可維護對話上下文並隨請求送出；後端預設保持對話歷史無狀態。
* 根據已上傳、已解析並已索引的文件進行檢索。
* 檢索前問題判定。
* 結構化 Issue Trace Answer。
* 來源引用、證據、信心與相似度顯示。
* 低信心與無結果狀態。
* Trace tree 的固定欄位分類、展開與收合。
* Issue Trace Search UI 依循 `.devflow/design/` 規格。

### Does Not Cover

* 檔案上傳、解析、索引與檔案列表；這些屬於 `g03-file-upload-and-list`。
* 答案評分面板、使用者回饋、AI 自我評估或 New Issue 建立；這些屬於 `g05-knowledge-feedback`。
* 回饋持久化。
* 檢索權重調整或自適應排名。
* 後端儲存使用者特定的對話歷史，除非下游 Objective 明確改變此約束。

---

## 3. Confirmed Decisions

* Issue Trace Search 的版面、狀態、互動與資料契約以 `.devflow/design/README.md` 和 `.devflow/design/Issue Trace Search.html` 為 UI 契約。
* 系統必須支援 `clarifying`、`Software Issue Assistant`、`lowConfidence` 與 `no_results` 等主要回答狀態。
* 回答必須以問題為導向的欄位結構呈現，而不是通用 RAG 段落。
* 答案的每個部分都必須保留證據可追溯性。
* 系統應避免不受支援的聲明和無引用的合成。
* 查詢缺乏足夠問題情境時，系統應先提出澄清問題，而不是直接猜測。
* 一旦有最小問題層上下文，系統可以觸發檢索。
* 後端對於使用者對話歷史記錄預設保持無狀態。
* 本 goal 明確排除 rating panel、AI self-assessment、feedback storage 和 New Issue modal；這些由 `g05-knowledge-feedback` 接續。

---

## 4. Downstream Artifacts

| Artifact                               | Path                                                                         |
| -------------------------------------- | ---------------------------------------------------------------------------- |
| Intent                                 | `.devflow/intent/i04-issue-trace-conversation.md`                            |
| Interview                              | `.devflow/interview/q04-issue-trace-conversation.md`                         |
| Objective                              | `.devflow/objective/o04-issue-trace-conversation.md`                         |
| Tasks                                  | `.devflow/tasks/o04/t{NN}-{slug}.md`                                         |
| Context updates (technical track only) | not applicable                                                               |

---

## 5. Success Condition

* [ ] 使用者可以在 Issue Trace Search 中輸入支援問題並送出。
* [ ] 不完整的使用者問題會觸發有針對性的澄清問題。
* [ ] 一旦最小問題層上下文可用，檢索就會開始。
* [ ] 系統可以根據已上傳與已解析文件回傳結構化 Issue Trace Answer。
* [ ] 答案包含固定欄位分類、Trace tree、來源引用、證據、信心與相似度資訊。
* [ ] 低信心與無結果狀態依設計呈現，並提供適當的下一步。
* [ ] 後端對於對話歷史記錄保持無狀態，除非下游文件明確核准偏離。
* [ ] Rating panel、AI self-assessment、feedback storage 與 New Issue modal 不會在此版本中實作。
* [ ] Issue Trace Search UI 已依 `.devflow/design/` 完成視覺、互動、狀態與無障礙驗證。

---

## 6. Cross-Track Reference

**Originating artifact:** none
**Related artifacts:** `g1-basic-rag`、`g2-issue-trace-rag`、`g3-problem-trace-acquisition`、`g03-file-upload-and-list`、`g05-knowledge-feedback`
