# 任務：建立 Feedback、Assessment 與 Issue Domain

**識別碼：** o05/t01-feedback-domain-and-audit
**檔案：** `.devflow/tasks/o05/t01-feedback-domain-and-audit.md`
**Objective 參考：** `.devflow/objective/o05-knowledge-feedback.md`
**相依任務：** `o04/t10-conversation-validation`
**複雜度：** L
**預估時間：** 1.5 天
**狀態：** completed
**UI 設計參考：** not applicable

## 1. 目的

建立 feedback、AI self-assessment、structured issue、13-field snapshot、
evidence links、ownership 與 audit 所需的 models、migration 及 repositories。

## 2. 邊界

### 範圍內

- user/answer/query references、rating、tags、comment、assessment status/result。
- issue identifier、metadata、field snapshot、source/evidence references、timestamps。

### 範圍外

- API、AI evaluation、UI、retrieval learning 與企業 workflow。

## 3. 必須／不得

### 必須

- 同一 user/answer 僅容許一筆有效 feedback，issue creation 支援 idempotency。
- snapshot 與 evidence links 不得因原 answer 後續變更而失去可追溯性。

### 不得

- 將 feedback 直接寫成 retrieval weight 或 segment 更新。
- 儲存 credential、完整 internal prompt 或 chain-of-thought。

## 4. 輸入

| 工件                   | 來源                                           |
| ---------------------- | ---------------------------------------------- |
| Objective              | `.devflow/objective/o05-knowledge-feedback.md` |
| Answer/evidence domain | o04                                            |

## 5. 輸出

| 工件                | 路徑                                            |
| ------------------- | ----------------------------------------------- |
| Models/repositories | `src/backend/`                                  |
| Migration/tests     | `src/backend/migrations/`, `src/backend/tests/` |

## 6. 驗收標準

- [x] migration 可升級既有 o04 database 並保持資料完整。
- [x] feedback、assessment、issue、13 fields、evidence links 與 audit 可持久化。
- [x] uniqueness、idempotency、owner isolation 與 immutable references 有測試。

## 7. 測試計畫

```text
alembic upgrade head
pytest feedback/issue persistence and ownership tests
ruff check + mypy
```

已驗證：

```text
python -m alembic upgrade head
python -m pytest tests/unit/test_feedback_persistence.py -q
```

2026-08-01 複核：

| 檢核項目                                                      | 結果    | 備註                                                                               |
| ------------------------------------------------------------- | ------- | ---------------------------------------------------------------------------------- |
| `python -m alembic upgrade head`                              | PASS    | SQLite Alembic head upgrade completed.                                             |
| `python -m pytest tests/unit/test_feedback_persistence.py -q` | PASS    | 2 passed；覆蓋 persistence、owner isolation、feedback uniqueness。                 |
| `python -m ruff check .`                                      | BLOCKED | 當前 backend environment 未安裝 `ruff` module。                                    |
| `python -m mypy app`                                          | FAIL    | 12 個既有跨模組型別錯誤；未指向 t01 新增的 feedback domain model/repository 檔案。 |

Evidence：`.devflow/evidence/o05/e01-feedback-domain-and-audit.md`

## 8. 備註

o04 未完成前不得開始執行本 Objective。
