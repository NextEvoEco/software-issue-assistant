# 任務：實作檔案上傳 API 與驗證

**識別碼：** o03/t02-upload-api-and-validation
**檔案：** `.devflow/tasks/o03/t02-upload-api-and-validation.md`
**Objective 參考：** `.devflow/objective/o03-file-upload-and-list.md`
**相依任務：** `o03/t01-file-domain-and-persistence`
**複雜度：** L
**預估時間：** 1.5 天
**狀態：** pending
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

- [ ] 合法單檔與多檔上傳回傳 ID、名稱、大小及上傳時間。
- [ ] 格式、MIME、大小、批次數量與 authentication 均有正反測試。
- [ ] 接收成功後建立 owner-scoped metadata 並只排入一次背景工作。

## 7. 測試計畫

```text
pytest upload API, validation and security tests
```

## 8. 備註

錯誤訊息應可直接映射為 frontend 使用者提示。
