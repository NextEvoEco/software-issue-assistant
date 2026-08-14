# Goal: 檔案上傳與列表

**ID:** g03-file-upload-and-list
**Track:** requirement
**Date:** 2026-07-29
**Status:** draft
**Roadmap Ref:** `.devflow/goal/roadmap.md`
**Interview Ref:** not yet created

---

## 1. Purpose

建立 Software Issue Assistant 的第三個功能版本基線：使用者可以上傳支援文件、看到處理進度，並在檔案列表中瀏覽文件、處理狀態與已解析欄位，使文件成為後續問答與知識回饋的可追溯證據來源。此 goal 對應 roadmap `v3`，重構自舊 `g1` 到 `g4` 中與文件蒐集、解析、索引、欄位分析和可追溯性相關的內容。

---

## 2. Scope

### Covers

* 檔案選擇、拖放與上傳。
* 上傳佇列與上傳進度顯示。
* 上傳後的解析、索引與就緒狀態。
* 檔案持久化與檔案元資料持久化。
* 支援格式的文字擷取與索引準備。
* 上傳文件自動分解為 Issue Trace 或 Problem Trace 片段。
* 共用片段模型，供後續檢索、答案組裝、回饋與問題建立使用。
* 檔案列表、檔案基本元資料、處理狀態與已解析欄位顯示。
* File Upload 與 File List UI 依循 `.devflow/design/` 規格。

### Does Not Cover

* 主要問答對話、澄清、答案卡與 Trace tree；這些屬於 `g04-issue-trace-conversation`。
* 答案評分、AI 自我評估、回饋持久化或 New Issue 建立；這些屬於 `g05-knowledge-feedback`。
* 在 File List 畫面手動觸發重新分析；解析應發生在上傳管線。
* 掃描版 PDF、僅影像文件、Excel、幻燈片或進階 `.doc` 轉換，除非下游 Objective 明確納入。
* 自適應檢索權重或自動學習循環。

---

## 3. Confirmed Decisions

* File Upload 與 File List 的版面、狀態、互動與資料契約以 `.devflow/design/README.md`、`.devflow/design/File Upload.html` 與 `.devflow/design/File List.html` 為 UI 契約。
* 檔案上傳管線至少包含 `Upload -> Parsing -> Indexing -> Ready` 階段。
* 檔案列表顯示上傳文件、基本元資料、處理狀態與最多數個已解析欄位標籤。
* 解析與索引結果必須保留來源檔案與可追溯元資料。
* 文件是證據來源，不是最終知識單元。
* 上傳文件應產生可供後續 Issue Trace Search 使用的共享片段結構。
* 檢索和聚合不得分叉到不相容的資料路徑。
* 後續回饋與問題建立需要能連回答案、證據與來源文件，因此此版本必須保留穩定的檔案與片段識別資料。

---

## 4. Downstream Artifacts

| Artifact                               | Path                                                                         |
| -------------------------------------- | ---------------------------------------------------------------------------- |
| Intent                                 | `.devflow/intent/g03-file-upload-and-list.md`                                |
| Interview                              | `.devflow/interview/g03-file-upload-and-list.md`                             |
| Objective                              | `.devflow/objective/o03-file-upload-and-list.md`                             |
| Tasks                                  | `.devflow/tasks/o03/t{NN}-{slug}.md`                                         |
| Context updates (technical track only) | not applicable                                                               |

---

## 5. Success Condition

* [ ] 使用者可以透過設計指定的 File Upload 流程選擇、拖放並上傳支援文件。
* [ ] 上傳佇列能顯示每個文件的進度、目前階段、錯誤與完成狀態。
* [ ] 上傳文件會經過解析、索引並進入 Ready 狀態。
* [ ] 檔案與檔案元資料會被持久化。
* [ ] 上傳文件會產生可追溯的 Issue Trace 或 Problem Trace 片段。
* [ ] 使用者可以在 File List 中瀏覽文件名稱、類型、大小、上傳時間、處理狀態與已解析欄位。
* [ ] File List 不會自行觸發重新分析；它只呈現上傳管線產生的狀態。
* [ ] 文件資料能作為後續 Issue Trace Search 的可追溯證據來源。
* [ ] File Upload 與 File List UI 已依 `.devflow/design/` 完成視覺、互動、狀態與無障礙驗證。

---

## 6. Cross-Track Reference

**Originating artifact:** none
**Related artifacts:** `g1-basic-rag`、`g2-issue-trace-rag`、`g3-problem-trace-acquisition`、`g4-knowledge-feedback`、`g04-issue-trace-conversation`、`g05-knowledge-feedback`
