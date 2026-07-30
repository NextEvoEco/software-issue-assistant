# 任務：實作 Issue Evidence Retrieval

**識別碼：** o04/t03-evidence-retrieval
**檔案：** `.devflow/tasks/o04/t03-evidence-retrieval.md`
**Objective 參考：** `.devflow/objective/o04-issue-trace-conversation.md`
**相依任務：** `o04/t02-problem-determination-clarification`
**複雜度：** L
**預估時間：** 2 天
**狀態：** pending
**UI 設計參考：** not applicable

## 1. 目的

依 problem determination 從 owner 可存取的已解析及索引 segments 檢索問題證據，
輸出有來源、locator、confidence 與 similarity 的欄位候選。

## 2. 邊界

### 範圍內

- 欄位導向 query、vector/keyword retrieval、evidence grouping 與 threshold。
- owner isolation、duplicate suppression、無結果及低信心訊號。

### 範圍外

- adaptive ranking、feedback learning、answer prose 與 UI。

## 3. 必須／不得

### 必須

- 每個候選保留原始 file/segment/citation 關聯。
- retrieval query 必須在資料來源層限制 owner。

### 不得

- 將無 evidence 的模型文字混入檢索結果。
- 使用其他使用者文件或未 ready 的文件。

## 4. 輸入

| 工件 | 來源 |
| --- | --- |
| Problem determination | `o04/t02-problem-determination-clarification` |
| Ready segments/index | o03 |

## 5. 輸出

| 工件 | 路徑 |
| --- | --- |
| Retrieval service | `src/backend/` |
| Retrieval/security tests | `src/backend/tests/`, `tests/data/` |

## 6. 驗收標準

- [ ] 欄位候選包含 source、locator、confidence 及 similarity。
- [ ] exact、partial、low-confidence、no-results 與 multilingual fixtures 通過。
- [ ] owner isolation、not-ready exclusion 與 unsupported-evidence tests 通過。

## 7. 測試計畫

```text
pytest retrieval, ranking-contract and ownership tests
```

## 8. 備註

只沿用已確認的技術基線，不在本任務調整 adaptive weights。
