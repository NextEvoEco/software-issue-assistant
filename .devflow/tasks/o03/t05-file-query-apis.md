# 任務：實作檔案列表與片段查詢 API

**識別碼：** o03/t05-file-query-apis
**檔案：** `.devflow/tasks/o03/t05-file-query-apis.md`
**Objective 參考：** `.devflow/objective/o03-file-upload-and-list.md`
**相依任務：** `o03/t01-file-domain-and-persistence`, `o03/t03-document-processing-pipeline`
**複雜度：** L
**預估時間：** 1 天
**狀態：** 進行中（查詢 API 完成，篩選與隔離驗收測試待補）
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/File List.html`

## 1. 目的

建立 owner-scoped `GET /api/files` 與 `GET /api/files/{id}/segments`，提供列表分頁、搜尋、多維篩選及 segment 查詢。

## 2. 邊界

### 範圍內

- 固定每頁 10 筆的分頁及 total。
- filename、file type、document type、日期範圍組合篩選。

### 範圍外

- 檔案詳情、刪除、下載、編輯及重新分析 API。

## 3. 必須／不得

### 必須

- 所有 query 均在資料庫層套用 owner filter。
- 無效頁碼、類型、日期及範圍須回傳一致 validation error。

### 不得

- 載入其他使用者資料後才在 application memory 過濾。
- 回傳實體檔案路徑或內部 storage key。

## 4. 輸入

| 工件                 | 來源                                             |
| -------------------- | ------------------------------------------------ |
| Persistence/segments | `o03/t01`, `o03/t03`                             |
| List data contract   | `.devflow/objective/o03-file-upload-and-list.md` |

## 5. 輸出

| 工件                  | 路徑                 |
| --------------------- | -------------------- |
| Query routes/services | `src/backend/`       |
| Query/API tests       | `src/backend/tests/` |

## 6. 驗收標準

- [x] list response 包含 finalized contract 的所有欄位、total、page 與 limit。
- [ ] 四種篩選可單獨及組合使用，結果與 total 正確；repository 只有
      file type + document type 組合測試，尚缺 filename、日期範圍及四種
      filter 的 API 單獨／組合測試。
- [ ] segment 與 list endpoints 通過 owner isolation、validation 及 pagination
      tests；目前 foreign 404 integration test 呼叫的是 status endpoint，
      尚未直接驗證 list／segments，且無 API pagination 與 invalid query tests。

## 7. 測試計畫

```text
pytest file-list, filter, segment and ownership API tests
```

## 8. 備註

UI 設計參考僅用於確認 API 能提供 row 所需資料。

### 2026-07-31 驗收檢核

- 執行
  `python -m pytest -q tests/integration/test_file_query_api.py tests/unit/test_file_persistence.py`：
  5 passed。
- `_serialize_file()` 已回傳 finalized contract 的 `id`、`name`、`mime`、
  `size`、`uploadedAt`、`type`、`documentType`、`stage`、`parsedFields`；
  list response 另含 `total`、`page`、`limit`。
- Segments response 已包含 `id`、`fileId`、`content`、`fieldType`、
  page/line locator 與 `uploadedAt`。
- Repository 會在 database query 先套用 owner filter，再套用 search、file type、
  document type、start/end date，未在 application memory 過濾。
- 現有 integration test 只確認預設 list 可取得資料、`limit == 10` 及 segments
  非空；沒有逐欄 assertion，也沒有 page 2、total 邊界或 empty page 測試。
- 現有 filter test 只在 repository 層驗證 file type + document type；需補
  filename、file type、document type、日期範圍各自及多維組合的 endpoint tests。
- 需補 `page=0`、無效 `limit`、無效 `fileType`、無效日期及
  `startDate > endDate` 的一致 422 contract tests。
- 需建立另一位使用者的資料，直接驗證 list 不會出現、segments 回傳 404；
  目前 foreign test 實際驗證的是 `/status`。
- 任務邊界寫「固定每頁 10 筆」，但 endpoint 接受 `limit=1..100`；應先與
  Objective 的 finalized contract 統一後再完成 pagination 驗收。
- 實作證據：`.devflow/evidence/o03/e05-file-query-apis.md`；目前 evidence
  將 status 標為 completed，但沒有記錄上述 filter、validation 與 pagination
  測試。
