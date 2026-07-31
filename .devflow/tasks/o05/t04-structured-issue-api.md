# 任務：實作 Structured Issue API

**識別碼：** o05/t04-structured-issue-api
**檔案：** `.devflow/tasks/o05/t04-structured-issue-api.md`
**Objective 參考：** `.devflow/objective/o05-knowledge-feedback.md`
**相依任務：** `o05/t01-feedback-domain-and-audit`
**複雜度：** L
**預估時間：** 1.5 天
**狀態：** completed
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html`

## 1. 目的

提供由 supported answer 建立 structured issue 的 preview/create contract，保存
metadata、13 fields、query/answer snapshot、source 及 evidence links。

## 2. 邊界

### 範圍內

- 預填資料取得、欄位驗證、stable `ISS-…` ID、idempotency 與 authorization。
- editable metadata/fields、read-only source/evidence references。

### 範圍外

- issue list/detail、企業審批、外部 ticket system integration。

## 3. 必須／不得

### 必須

- 只允許 answer owner 以其可存取 evidence 建立 issue。
- 使用者編輯 snapshot fields 後仍保留原 source/evidence references。

### 不得

- 反向修改原 answer、segments 或 index。
- 接受 client 偽造的 owner、answer 或 evidence references。

## 4. 輸入

| 工件             | 來源                                |
| ---------------- | ----------------------------------- |
| Issue domain     | `o05/t01-feedback-domain-and-audit` |
| Supported answer | o04                                 |

## 5. 輸出

| 工件                  | 路徑                 |
| --------------------- | -------------------- |
| Issue routes/services | `src/backend/`       |
| API/security tests    | `src/backend/tests/` |

## 6. 驗收標準

- [x] preview 包含 metadata、固定 13 fields、source、query/answer 與 evidence links。
- [x] create 回傳 stable ID，duplicate retry 不建立重複 issue。
- [x] tampered references、non-owner、invalid metadata/fields 皆被安全拒絕。

## 7. 測試計畫

```text
pytest issue preview/create, snapshot, idempotency and authorization tests
```

已驗證：

```text
python -m pytest tests/integration/test_issue_api.py tests/unit/test_feedback_persistence.py -q
```

2026-08-01 複核：

| 檢核項目                                                                                          | 結果 | 備註                                                                                                                                                                  |
| ------------------------------------------------------------------------------------------------- | ---- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `python -m pytest tests/integration/test_issue_api.py tests/unit/test_feedback_persistence.py -q` | PASS | 5 passed；覆蓋 preview 13 fields/source/evidence、create stable ID/idempotency、invalid metadata、unsupported answer、owner isolation 與 persistence 前置。           |
| Server-owned references 檢查                                                                      | PASS | `IssueCreateRequest` 不接受 client `source`/`evidence`；`IssueService.create` 從 persisted answer snapshot 重建 source/evidence，只套用允許的 13 個 editable fields。 |
| 原始資料不反向修改檢查                                                                            | PASS | create flow 僅寫入 `structured_issues` snapshot/audit，不修改 original answer、segments 或 index。                                                                    |

Evidence：`.devflow/evidence/o05/e04-structured-issue-api.md`

## 8. 備註

本版本只提供從當前 answer 建立 issue 的流程。
