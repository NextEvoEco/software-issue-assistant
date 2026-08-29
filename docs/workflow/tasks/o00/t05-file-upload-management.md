---
meta:
  type: task
  id: "o00-t05-file-upload-management"
  title: "File Upload, Problem Trace Extraction, and File Management"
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
  execution_boundary: "docs/workflow/boundaries/o00-t05-file-upload-management.md"
  evidence: "docs/workflow/evidence/o00-t05-file-upload-management.md"
  primary: "docs/specs/srs.md"
  related:
    - "docs/workflow/tasks/o00/plan.md"
    - "docs/design/file_upload.html"
    - "docs/design/file_list.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t01-foundation-infrastructure.md"
    - "docs/workflow/tasks/o00/t02-authentication-access-control.md"
  supersedes: []
  superseded_by: null
---

# Task: 檔案上傳、Problem Trace 擷取與檔案管理

> 這是一個 Implementation Task。它的 Execution Task Boundary 與
> `docs/workflow/boundaries/` 下所有 specification Boundary 是分開的。

---

## 1. 目的

實作文件上傳（單檔/多檔，含文件類型選擇）、四階段處理管線（Upload/Parsing/Indexing/Ready）
並附可見進度、Problem Trace fragment 擷取與 15 欄位/三分類覆蓋度、檔案持久化與附右側詳情
面板的檔案列表、支援格式驗證，以及軟刪除與保留/清除生命週期。任務完成後，使用者可以上傳
支援的文件、看著它們變成具可見欄位覆蓋度的可檢索證據、瀏覽並檢視自己的檔案，並在有可恢復期
的情況下安全刪除檔案。

---

## 2. Boundary

### In Scope

* 附文件類型選擇的檔案選擇/上傳（`FR-FILES-001`）。
* 跨處理階段的上傳佇列與進度（`FR-FILES-002`）。
* 附 RAG 欄位覆蓋度呈現的 Upload/Parsing/Indexing/Ready 管線（`FR-FILES-003`）。
* 檔案持久化——內容存於 local storage，metadata 存於 SQLite（`FR-FILES-004`）。
* 支援格式（Markdown、TXT、PDF、DOCX）、20 MB 上限、不支援檔案提示（`FR-FILES-005`）。
* 文件分解為映射至 Problem Trace 欄位的 evidence chunk（`FR-FILES-006`）。
* 附搜尋/篩選與右側詳情面板的檔案列表（`FR-FILES-007`）。
* 附 30 天可恢復 / 90 天清除的檔案操作與軟刪除（`FR-FILES-008`）。

### Out of Scope

* 消費這些證據的搜尋/consultation 與答案產生（T06）。
* Feedback 與 New Issue 建立（T07）——即使 New Issue 記錄最終會透過本任務所建立的
  擷取/索引邊界成為可檢索證據，該串接是在 T07 實作，消費本任務已建好的擷取邊界。

---

## 3. Must / Must Not

### Must

* 依 `FR-FILES-005`，以清楚訊息拒絕不支援格式、過大檔案與 image-only/掃描文件。
* 保持解析欄位覆蓋度與 15 欄位、三分類（`Problem Profile`、`Cause & Scope`、`Resolution`）模型
  及其綠色/灰色 covered/missing 語意一致。
* 在每個擷取的 evidence chunk 上保留穩定的 source-file 與 location 參照。
* 實作軟刪除，附 30 天可恢復期、90 天後清除檔案內容與索引內容。
* 遵循 `docs/design/file_upload.html` 與 `docs/design/file_list.html`。

### Must Not

* Out of Scope 所列項目不得在此實作。

---

## 4. Inputs

| Artifact     | Source                                                                                                                     |
| ------------ | -------------------------------------------------------------------------------------------------------------------------- |
| SRS 需求     | `docs/specs/srs.md` §3.3（`FR-FILES-001`–`008`）、§4.1（`NFR-PERF-001`）、§4.4（`NFR-USE-001`）                            |
| SDS 設計     | `docs/specs/sds.md`（`SDS-CMP-005`、`SDS-CMP-006`、`SDS-FLOW-002`、`SDS-FLOW-005`、`SDS-OPS-002`）                         |
| CAS 護欄     | `docs/specs/cas.md`（`CAS-MOD-005`、`CAS-CON-005`、`CAS-INT-004`、`CAS-ASSURE-001`）                                       |
| CIS 指引     | `docs/specs/cis.md`（`DC-FILE-001`、`DC-FILE-002`、`DC-OPS-001`）                                                          |
| CSS 結構     | `docs/specs/css.md`（`CL-FILES-001`、`FN-FILES-001`）                                                                      |
| UI 設計規格  | `docs/design/file_upload.html`、`docs/design/file_list.html`                                                               |
| 依賴任務輸出 | `docs/workflow/tasks/o00/t01-foundation-infrastructure.md`、`docs/workflow/tasks/o00/t02-authentication-access-control.md` |

---

## 5. Outputs

| Artifact                    | Path                                                                       |
| --------------------------- | -------------------------------------------------------------------------- |
| 檔案生命週期 service 原始碼 | `src/backend/app/services/`、`src/backend/app/domain/` 內，對應 CSS `CL-FILES-001` |
| 擷取/索引整合               | `src/backend/app/adapters/`、`src/backend/app/persistence/` 內                     |
| 檔案上傳 + 檔案列表 UI      | `src/frontend/features/files/` 內                                          |
| 測試檔                      | 依未來 CSS 核准的測試佈局並置                                              |
| Execution Task Boundary     | `docs/workflow/boundaries/o00-t05-file-upload-management.md`               |
| Evidence                    | `docs/workflow/evidence/o00-t05-file-upload-management.md`                 |

---

## 6. Acceptance Criteria

* [x] 使用者可以透過檔案選擇對話框或拖放上傳單檔或多檔，並選擇必要的文件類型，符合
      `docs/design/file_upload.html`。
* [x] 上傳佇列顯示名稱、大小、進度、目前階段與錯誤；上傳中/解析中/索引中提供取消，
      已就緒項目提供移除/欄位顯示切換；就緒項目顯示 `N / 15 fields parsed`。
* [x] 每個檔案可見地經歷 Upload -> Parsing -> Indexing -> Ready，就緒項目顯示 15 欄位、
      三分類的覆蓋度，附綠色/灰色語意。
* [x] 上傳內容持久化至 local storage，metadata 存於 SQLite；fragment 保留 source-file 參照。
* [x] Markdown/TXT/PDF/DOCX 且 20 MB 以內會被接受；過大、不支援、掃描版 PDF 或 image-only
      文件會被拒絕或標記，並顯示清楚訊息。
* [x] 檔案列表支援依狀態、欄位覆蓋數與文件類型搜尋/篩選；選取後右側詳情面板更新，符合
      `docs/design/file_list.html`。
* [x] 刪除需要確認，軟刪除附 30 天可恢復期，90 天後清除檔案內容與索引內容。

---

## 7. Test Plan

涵蓋 `docs/specs/sts.md` 的 `STS-TC-UNIT-004`（file lifecycle state）、`STS-TC-INT-003`
（upload/extraction/storage/vector indexing integration）、`STS-TC-INT-006`
（retention/audit/purge lifecycle 中的檔案部分），以及 `STS-TC-E2E-004`（file upload、
field coverage 與 soft delete workflow）。

```
執行針對檔案生命週期狀態轉換產生的 unit test；
執行針對 upload -> extraction -> indexing 與 retention/purge 資格產生的 integration test；
執行針對完整 upload -> field coverage -> delete workflow 產生的 E2E test。
```

---

## 8. Notes

`STS-TC-INT-006` 也涵蓋稽核日誌保留（由 T03 負責）；本任務只負責該 integration test 中
檔案內容/索引內容的部分。
