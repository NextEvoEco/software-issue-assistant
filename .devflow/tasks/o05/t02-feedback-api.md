# 任務：實作 Feedback API

**識別碼：** o05/t02-feedback-api
**檔案：** `.devflow/tasks/o05/t02-feedback-api.md`
**Objective 參考：** `.devflow/objective/o05-knowledge-feedback.md`
**相依任務：** `o05/t01-feedback-domain-and-audit`
**複雜度：** L
**預估時間：** 1 天
**狀態：** completed
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html`

## 1. 目的

建立 supported answer 的 feedback submit/read contract，驗證 1–10 rating、
design-defined tags 與最多 500 字 comment，並在保存成功後排入 assessment。

## 2. 邊界

### 範圍內

- authenticated endpoint、validation、authorization、idempotency、error contract。
- supported-answer eligibility 與 assessment pending status。

### 範圍外

- AI assessment 執行、frontend 與 feedback 修改/刪除。

## 3. 必須／不得

### 必須

- 未提供 rating、無效 tags、過長 comment 或不適用 answer 必須拒絕。
- feedback commit 成功後才可觸發 assessment job。

### 不得

- 接受非 owner 或 clarifying/no-results feedback。
- 因 assessment enqueue 失敗而遺失已成功保存的 user feedback。

## 4. 輸入

| 工件               | 來源                                      |
| ------------------ | ----------------------------------------- |
| Feedback domain    | `o05/t01-feedback-domain-and-audit`       |
| Rating UI contract | `.devflow/design/Issue Trace Search.html` |

## 5. 輸出

| 工件                     | 路徑                 |
| ------------------------ | -------------------- |
| Feedback routes/services | `src/backend/`       |
| API/security tests       | `src/backend/tests/` |

## 6. 驗收標準

- [x] valid feedback 保存完整 refs、payload、timestamp 並回傳 assessment pending。
- [x] validation、eligibility、owner isolation 及 duplicate retry tests 通過。
- [x] job enqueue failure 保留 feedback 並呈現可恢復狀態。

## 7. 測試計畫

```text
pytest feedback API, validation, idempotency and authorization tests
```

已驗證：

```text
python -m pytest tests/integration/test_feedback_api.py -q
python -m pytest tests/integration/test_chat_api.py tests/unit/test_feedback_persistence.py -q
```

2026-08-01 複核：

| 檢核項目                                                                                         | 結果 | 備註                                                                                                              |
| ------------------------------------------------------------------------------------------------ | ---- | ----------------------------------------------------------------------------------------------------------------- |
| `python -m pytest tests/integration/test_feedback_api.py -q`                                     | PASS | 4 passed；覆蓋 valid feedback、validation/eligibility、owner isolation/idempotency、enqueue failure persistence。 |
| `python -m pytest tests/integration/test_chat_api.py tests/unit/test_feedback_persistence.py -q` | PASS | 7 passed；確認 chat answer `answerId` contract 與 t01 persistence 前置仍有效。                                    |

Evidence：`.devflow/evidence/o05/e02-feedback-api.md`

## 8. 備註

API response 需可直接驅動 submitting、submitted 與 assessment states。
