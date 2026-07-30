# Goal: 知識回饋

**ID:** g05-knowledge-feedback
**Track:** requirement
**Date:** 2026-07-29
**Status:** confirmed
**Roadmap Ref:** `.devflow/goal/roadmap.md`
**Interview Ref:** `.devflow/interview/q05-knowledge-feedback.md`

---

## 1. Purpose

建立 Software Issue Assistant 的第五個功能版本基線：使用者可以對答案品質提供回饋，系統可以在回饋後產生 AI 自我評估，並可將弱答案或未解案例轉換為保留 Problem Trace 上下文與證據連結的結構化問題。此 goal 對應 roadmap `v5`，重構自舊 `g4-knowledge-feedback`。

---

## 2. Scope

### Covers

* 答案評分面板。
* 使用者評分、快速標籤與評論提交。
* 使用者提交回饋後觸發 AI 自我評估。
* AI 自評結果顯示，包含總分與多個品質維度。
* 回饋記錄持久化並連結到相關答案上下文。
* 從目前答案建立結構化問題。
* 建立的問題保留來源查詢、答案、Problem Trace 欄位與連結證據。
* 問題建立後確認與可追溯連結。
* Issue Trace Search 中的回饋與 New Issue UI 依循 `.devflow/design/` 規格。

### Does Not Cover

* 重新定義主要問答、澄清、檢索與 Trace tree 流程；這些屬於 `g04-issue-trace-conversation`。
* 檔案上傳、解析、索引與檔案列表；這些屬於 `g03-file-upload-and-list`。
* 根據回饋自動調整檢索權重。
* 自適應檢索學習、成功率或重用驅動的排名演變。
* 人類確認學習循環。
* 企業審批流程。

---

## 3. Confirmed Decisions

* 知識回饋 UI 以 `.devflow/design/README.md` 和 `.devflow/design/Issue Trace Search.html` 中的 rating panel、AI self-assessment 與 New Issue modal 規格為 UI 契約。
* Rating panel 只出現在支援的 Issue Trace Answer 類型上，不出現在澄清或無結果狀態。
* 使用者提交回饋前，Submit Feedback 必須被阻擋直到有評分。
* AI 自我評估應在使用者提交回饋後計算，不應預設拖慢主要答案流程。
* 自我評估至少包含總分、相關性、準確性、完整性、可追溯性與可操作性。
* 回饋記錄必須保留答案或查詢連結、使用者評分、評論、標籤、AI 自評結果與時間戳或等效稽核上下文。
* New Issue 建立流程必須保留問題標識符、來源查詢或答案連結、相關 Problem Trace 欄位與連結證據。
* 此版本收集品質訊號，但不自動從品質訊號學習。

---

## 4. Downstream Artifacts

| Artifact                               | Path                                                                         |
| -------------------------------------- | ---------------------------------------------------------------------------- |
| Intent                                 | `.devflow/intent/i05-knowledge-feedback.md`                                  |
| Interview                              | `.devflow/interview/q05-knowledge-feedback.md`                               |
| Objective                              | `.devflow/objective/o05-knowledge-feedback.md`                               |
| Tasks                                  | `.devflow/tasks/o05/t{NN}-{slug}.md`                                         |
| Context updates (technical track only) | not applicable                                                               |

---

## 5. Success Condition

* [ ] 使用者可以在支援的答案上看到答案評分面板。
* [ ] 使用者可以提交評分、快速標籤與可選評論。
* [ ] 未選擇評分前不能提交回饋。
* [ ] 使用者提交回饋後會觸發 AI 自我評估。
* [ ] AI 自評結果包含總分與相關性、準確性、完整性、可追溯性、可操作性等維度。
* [ ] 回饋被持久化並連結到相關答案上下文。
* [ ] 使用者可以根據當前答案建立結構化問題。
* [ ] 建立的問題保留 Problem Trace 上下文與連結證據。
* [ ] 系統不會根據回饋自動調整權重或啟用自適應學習。
* [ ] Rating panel、AI self-assessment 與 New Issue modal 已依 `.devflow/design/` 完成視覺、互動、狀態與無障礙驗證。

---

## 6. Cross-Track Reference

**Originating artifact:** none
**Related artifacts:** `g4-knowledge-feedback`、`g04-issue-trace-conversation`
