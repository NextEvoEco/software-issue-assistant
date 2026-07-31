# 任務：實作檔案上傳 API 與驗證

**識別碼：** o03/t02-upload-api-and-validation
**檔案：** `.devflow/tasks/o03/t02-upload-api-and-validation.md`
**Objective 參考：** `.devflow/objective/o03-file-upload-and-list.md`
**相依任務：** `o03/t01-file-domain-and-persistence`
**複雜度：** L
**預估時間：** 1.5 天
**狀態：** 進行中（API 與驗證完成，背景工作排程時序待修正）
**UI 設計參考：** not applicable

## 1. 目的

建立 `POST /api/files` multipart endpoint，安全接收最多 5 個檔案、保存內容與 metadata，並啟動非同步處理。

## 2. 邊界

### 範圍內

- PDF、DOCX、PPTX、XLSX、TXT、MD 與每檔 20 MB 驗證。
- 檔名、MIME、內容型態、批次數量、owner 與錯誤契約。

### 範圍外

- 文件解析、索引、SSE 與 frontend。

## 3. 必須／不得

### 必須

- 後端不得信任前端提供的 MIME 或副檔名。
- 批次驗證失敗須依 Objective 的完全拒絕策略回傳清晰原因。

### 不得

- 接受超過限制、未支援或未登入的請求。
- 在 API request thread 執行完整解析與索引。

## 4. 輸入

| 工件              | 來源                                             |
| ----------------- | ------------------------------------------------ |
| Domain/repository | `o03/t01-file-domain-and-persistence`            |
| Upload contract   | `.devflow/objective/o03-file-upload-and-list.md` |

## 5. 輸出

| 工件               | 路徑                 |
| ------------------ | -------------------- |
| Route/service      | `src/backend/`       |
| API/security tests | `src/backend/tests/` |

## 6. 驗收標準

- [x] 合法單檔與多檔上傳回傳 ID、名稱、大小及上傳時間。
- [x] 格式、MIME、大小、批次數量與 authentication 均有正反測試。
- [ ] 接收成功後建立 owner-scoped metadata 並只排入一次背景工作；目前
      `enqueue_file_processing()` 在 `db.commit()` 前執行，可能讓背景工作
      讀取尚未提交的 metadata，或在 commit 失敗時仍啟動。

## 7. 測試計畫

```text
pytest upload API, validation and security tests
```

## 8. 備註

錯誤訊息應可直接映射為 frontend 使用者提示。

### 2026-07-31 驗收檢核

- 執行
  `python -m pytest -q tests/unit/test_file_validation.py tests/integration/test_file_upload_api.py`：
  11 passed。
- 合法單檔及三檔批次上傳均回傳 `id`、`name`、`size`、`uploadedAt`。
- PDF、Office Open XML、TXT、MD 採內容判定；偽造副檔名／MIME、未支援格式、
  超過 20 MB、超過 5 檔及未登入請求均有拒絕測試。
- `validate_batch()` 會在任何檔案驗證失敗時回傳空的 validated list，符合
  整批拒絕策略。
- metadata 使用登入使用者的 `owner.id` 建立，儲存路徑也依 owner 分隔。
- queue 的同時重複 enqueue 測試通過，但目前 enqueue 發生在 transaction
  commit 前；應先成功 commit，再為每個 accepted file 排入一次工作，並補上
  commit failure 不得啟動工作的反例測試。
- 實作證據：`.devflow/evidence/o03/e02-upload-api-and-validation.md`。
