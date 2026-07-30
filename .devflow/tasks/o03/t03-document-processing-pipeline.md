# 任務：實作文件處理與索引管線

**識別碼：** o03/t03-document-processing-pipeline
**檔案：** `.devflow/tasks/o03/t03-document-processing-pipeline.md`
**Objective 參考：** `.devflow/objective/o03-file-upload-and-list.md`
**相依任務：** `o03/t02-upload-api-and-validation`
**複雜度：** L
**預估時間：** 2 天
**狀態：** pending
**UI 設計參考：** not applicable

## 1. 目的

建立 `Upload → Parsing → Indexing → Ready` 背景管線，解析支援格式、推估文件類型及 Software Issue fields，並產生可檢索 segments。

## 2. 邊界

### 範圍內

- 格式 adapter、文字與 locator 擷取、AI 欄位推估、ChromaDB indexing。
- 狀態轉移、progress、錯誤回滾、冪等重試。

### 範圍外

- 掃描 PDF OCR、舊 `.doc`、人工欄位編輯及自動學習。

## 3. 必須／不得

### 必須

- segment 保存 file ID、excerpt、field type、locator 與 timestamp。
- parsing/indexing 失敗進入 `error`，不得留下可檢索 partial segments/vectors。

### 不得

- 將 unsupported content 猜測成 evidence。
- 重試時產生重複 segments 或 vectors。

## 4. 輸入

| 工件                  | 來源                                                                   |
| --------------------- | ---------------------------------------------------------------------- |
| Uploaded file/job     | `o03/t02-upload-api-and-validation`                                    |
| Parser/vector context | `.devflow/context/architecture.md`, `.devflow/context/llm-provider.md` |

## 5. 輸出

| 工件                     | 路徑                                |
| ------------------------ | ----------------------------------- |
| Workers/parsers/indexers | `src/backend/`                      |
| Fixtures/tests           | `tests/data/`, `src/backend/tests/` |

## 6. 驗收標準

- [ ] 六種支援格式皆有 deterministic parser fixture。
- [ ] 成功流程依序轉換狀態並建立 document type、parsed fields、segments 與 vectors。
- [ ] 各階段失敗與重試均保持 atomic、冪等且不留下 partial index。

## 7. 測試計畫

```text
pytest parser, pipeline, indexing and retry tests
```

## 8. 備註

測試不得依賴付費 provider；以 adapter fake 驗證結構化輸出。
