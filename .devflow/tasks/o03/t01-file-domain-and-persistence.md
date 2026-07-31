# 任務：建立檔案與片段資料基礎

**識別碼：** o03/t01-file-domain-and-persistence
**檔案：** `.devflow/tasks/o03/t01-file-domain-and-persistence.md`
**Objective 參考：** `.devflow/objective/o03-file-upload-and-list.md`
**相依任務：** none
**複雜度：** L
**預估時間：** 1 天
**狀態：** 已完成
**UI 設計參考：** not applicable

## 1. 目的

建立檔案 metadata、處理狀態、文件類型、parsed fields、Software Issue segments 與使用者 ownership 所需的資料模型、migration 及 repository。

## 2. 邊界

### 範圍內

- SQLAlchemy models、Alembic migration、repository 與狀態 enum。
- 檔案、片段、使用者及處理 generation 的關聯與約束。

### 範圍外

- 上傳 API、解析器、SSE 與 UI。

## 3. 必須／不得

### 必須

- 支援 `upload | parsing | indexing | ready | error` 狀態。
- 檔案與片段必須綁定 owner，locator 可保存頁碼或行號。

### 不得

- 加入刪除、下載、詳情頁或手動重新分析功能。
- 將 API key 或完整敏感文件內容寫入 log。

## 4. 輸入

| 工件             | 來源                                             |
| ---------------- | ------------------------------------------------ |
| Objective        | `.devflow/objective/o03-file-upload-and-list.md` |
| Database context | `.devflow/context/database-schema.md`            |

## 5. 輸出

| 工件                | 路徑                                            |
| ------------------- | ----------------------------------------------- |
| Models/repositories | `src/backend/`                                  |
| Migration/tests     | `src/backend/migrations/`, `src/backend/tests/` |

## 6. 驗收標準

- [x] migration 可在空資料庫及既有資料庫升級與回復。
- [x] metadata、document type、stage、parsed fields 與 segments 可持久化。
- [x] repository 查詢強制套用 owner isolation，並有跨使用者反例測試。

## 7. 測試計畫

```text
alembic upgrade head
pytest persistence and ownership tests
ruff check + mypy
```

## 8. 備註

只建立本 Objective 需要的最小資料結構。

### 2026-07-31 驗收檢核

- 執行 `python -m pytest -q tests/unit/test_file_persistence.py`：
  3 passed。
- 使用獨立暫存 SQLite DB 驗證空資料庫
  `upgrade head → downgrade base`：通過。
- 使用另一個獨立暫存 SQLite DB 驗證既有 001 schema
  `upgrade 001 → upgrade head → downgrade 001`：通過。
- metadata、document type、stage、parsed fields、segments 與 page/line
  locator 的持久化測試通過。
- file 與 segment repositories 均以 `owner_id` 篩選；跨使用者
  `get/list` 反例測試通過。
- `ruff`／`mypy` 組合驗證程序在本機未產生輸出並持續停滯，已停止程序；
  此項不屬於本任務三項明列驗收標準，後續仍應在完整品質檢核中補跑。
- 實作證據：`.devflow/evidence/o03/e01-file-domain-and-persistence.md`。
