# 任務：實作 Issue Evidence Retrieval

**識別碼：** o04/t03-evidence-retrieval
**檔案：** `.devflow/tasks/o04/t03-evidence-retrieval.md`
**Objective 參考：** `.devflow/objective/o04-issue-trace-conversation.md`
**相依任務：** `o04/t02-problem-determination-clarification`
**複雜度：** L
**預估時間：** 2 天
**狀態：** 進行中（owner/ready 過濾完成，檢索情境與 evidence 完整性待補）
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

| 工件                  | 來源                                          |
| --------------------- | --------------------------------------------- |
| Problem determination | `o04/t02-problem-determination-clarification` |
| Ready segments/index  | o03                                           |

## 5. 輸出

| 工件                     | 路徑                                |
| ------------------------ | ----------------------------------- |
| Retrieval service        | `src/backend/`                      |
| Retrieval/security tests | `src/backend/tests/`, `tests/data/` |

## 6. 驗收標準

- [x] 欄位候選包含 source、locator、confidence 及 similarity。
- [ ] exact、partial、low-confidence、no-results 與 multilingual fixtures 通過；
      現有測試只涵蓋一個英文命中案例，未直接驗證各門檻與多語資料。
- [ ] owner isolation、not-ready exclusion 與 unsupported-evidence tests 通過；
      owner/not-ready 已通過，但尚未拒絕不存在、generation 過期或未知
      `field_type` 的 vector evidence。

## 7. 測試計畫

```text
pytest retrieval, ranking-contract and ownership tests
```

## 8. 備註

只沿用已確認的技術基線，不在本任務調整 adaptive weights。

### 2026-07-31 驗收檢核

- 執行 `python -m pytest tests/unit/test_evidence_retrieval.py -q`：
  2 passed。
- 已確認候選包含 file/segment 關聯、file name、MIME、page/line locator、
  confidence 與 similarity；固定欄位 grouping 亦存在。
- `_ready_files_for_owner()` 在 SQL query 同時限制 `owner_id` 與 `stage=ready`；
  `VectorIndexer.search()` 也接收 owner，因此既有 owner isolation 與 not-ready
  反例通過。
- 測試沒有 exact、partial、low-confidence、no-results threshold 邊界、
  multilingual、duplicate suppression 或 limit/ranking stability 案例。
- retrieval 只以 vector record 的 `file_id` 是否屬於 ready files 判斷可用性；
  `_locator_for_segment()` 查不到對應 database segment 時回傳空 locator，但候選
  仍被保留，無法排除索引孤兒或 fabricated evidence。
- vector record、database segment 與 ready file 的 `processing_generation`
  沒有交叉核對，重新處理後可能取回舊 generation 的 evidence。
- 未知 `field_type` 目前會被改標為 `problem_description`，而不是拒絕，違反
  「不得將無 evidence 的模型文字混入結果」及 unsupported-evidence 驗收意圖。
- 實作證據：`.devflow/evidence/o04/e03-evidence-retrieval.md`。
