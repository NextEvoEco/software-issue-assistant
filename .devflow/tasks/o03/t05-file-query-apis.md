# 任務：實作檔案列表與片段查詢 API

**識別碼：** o03/t05-file-query-apis
**檔案：** `.devflow/tasks/o03/t05-file-query-apis.md`
**Objective 參考：** `.devflow/objective/o03-file-upload-and-list.md`
**相依任務：** `o03/t01-file-domain-and-persistence`, `o03/t03-document-processing-pipeline`
**複雜度：** L
**預估時間：** 1 天
**狀態：** pending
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

- [ ] list response 包含 finalized contract 的所有欄位、total、page 與 limit。
- [ ] 四種篩選可單獨及組合使用，結果與 total 正確。
- [ ] segment 與 list endpoints 通過 owner isolation、validation 及 pagination tests。

## 7. 測試計畫

```text
pytest file-list, filter, segment and ownership API tests
```

## 8. 備註

UI 設計參考僅用於確認 API 能提供 row 所需資料。
