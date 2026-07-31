# 任務：實作文件處理與索引管線

**識別碼：** o03/t03-document-processing-pipeline
**檔案：** `.devflow/tasks/o03/t03-document-processing-pipeline.md`
**Objective 參考：** `.devflow/objective/o03-file-upload-and-list.md`
**相依任務：** `o03/t02-upload-api-and-validation`
**複雜度：** L
**預估時間：** 2 天
**狀態：** 進行中（基礎管線完成，六格式、ChromaDB 與冪等驗收待補）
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

- [ ] 六種支援格式皆有 deterministic parser fixture；目前
      `tests/data/` 只有 TXT、MD，且自動化測試只直接驗證 TXT fixture。
- [ ] 成功流程依序轉換狀態並建立 document type、parsed fields、segments 與
      vectors；TXT 流程已通過，但目前只有 in-memory vector indexer，尚未實作
      本任務範圍要求的 ChromaDB adapter。
- [ ] 各階段失敗與重試均保持 atomic、冪等且不留下 partial index；目前只測試
      parsing failure，不包含 indexing failure、DB commit failure、cleanup
      failure 與重試不重複 segments／vectors。

## 7. 測試計畫

```text
pytest parser, pipeline, indexing and retry tests
```

## 8. 備註

測試不得依賴付費 provider；以 adapter fake 驗證結構化輸出。

### 2026-07-31 驗收檢核

- 執行 `python -m pytest -q tests/unit/test_file_processing_pipeline.py`：
  3 passed。
- 現有測試確認 TXT fixture 可解析、成功流程會建立 document type、segments
  與 in-memory vectors，最後進入 `ready`。
- 缺少 PDF、DOCX、PPTX、XLSX 的 deterministic fixtures 與六格式參數化測試；
  `sample.md` 存在，但目前 pipeline test 未直接驗證。
- `vector_indexer.py` 只有抽象介面與 `InMemoryVectorIndexer`，尚無 ChromaDB
  實作、collection metadata、持久化及刪除驗證。
- 現有 error test 只使用不存在的 PDF 路徑觸發 parsing failure，確認沒有殘留
  database segments；尚未驗證 partial vectors。
- 需以可注入失敗的 parser／indexer／session adapter 補上 parsing、indexing、
  commit、cleanup 各階段反例。
- 需對同一 file/generation 連續處理至少兩次，確認 segments 與 vectors 不重複，
  並驗證失敗後重試可回到 `ready`。
- 實作證據：`.devflow/evidence/o03/e03-document-processing-pipeline.md`；該文件
  將狀態標為 completed，但 Known Limitations 已明載 ChromaDB adapter deferred，
  與本任務驗收範圍不一致。
