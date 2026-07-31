# 任務：實作問題判定與澄清

**識別碼：** o04/t02-problem-determination-clarification
**檔案：** `.devflow/tasks/o04/t02-problem-determination-clarification.md`
**Objective 參考：** `.devflow/objective/o04-issue-trace-conversation.md`
**相依任務：** `o04/t01-conversation-contract`
**複雜度：** L
**預估時間：** 1.5 天
**狀態：** 進行中（基礎判定已建立，多輪角色隔離與禁止性測試待補）
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html`

## 1. 目的

判定使用者問題是否具備最小問題層上下文；不足時產生有針對性的澄清問題，
足夠時輸出可供 retrieval 使用的 problem determination。

## 2. 邊界

### 範圍內

- 問題主題、症狀、目標模組、環境、版本及缺少資訊判定。
- 多輪 frontend context 的安全解析與 clarification response。

### 範圍外

- evidence retrieval、最終答案及對話歷史持久化。

## 3. 必須／不得

### 必須

- 不足資訊時不得觸發最終答案 generation。
- clarification 必須針對缺少欄位，避免通用或重複提問。

### 不得

- 猜測使用者未提供的問題事實。
- 保存完整個人對話至 backend database。

## 4. 輸入

| 工件                     | 來源                            |
| ------------------------ | ------------------------------- |
| Conversation contract    | `o04/t01-conversation-contract` |
| Current frontend context | request payload                 |

## 5. 輸出

| 工件                  | 路徑                                |
| --------------------- | ----------------------------------- |
| Determination service | `src/backend/`                      |
| Deterministic tests   | `src/backend/tests/`, `tests/data/` |

## 6. 驗收標準

- [ ] 完整、不完整、模糊及多輪補充案例得到預期判定；既有 happy-path
      測試通過，但 assistant 澄清問題會被當成使用者提供的 slot 內容。
- [ ] clarification questions 對應缺少資訊，取得最小上下文後停止追問；
      單輪缺少欄位對應正確，但尚未防止 assistant 問句造成提前停止或跨輪
      重複提問。
- [ ] unsupported assumptions 與 backend history persistence 均有禁止性測試；
      現有 assumption test 只檢查 `confirmed_cause`，history test 只攔截
      `builtins.open`，未覆蓋 ORM/repository/database write。

## 7. 測試計畫

```text
pytest problem-determination and clarification tests
```

## 8. 備註

若 provider 或 context-window 策略未定義，另開 technical interview。

### 2026-07-31 驗收檢核

- 執行 `python -m pytest tests/unit/test_problem_determination.py -q`：
  6 passed。
- 完整、不完整、模糊輸入及多輪補充的既有案例均通過。
- 額外反例：
  `query="App fails"`，context 只有 assistant 訊息
  `"Which version is affected and what symptom do you see?"`；實際結果為
  `sufficient=True`，並錯誤填入 problem、symptom、version 三個 slots。
- 根因是 `_combined_text()` 不分角色合併所有 messages，`_detect_slots()` 又以
  keyword presence 判定，因此 assistant 的澄清問題會被視為使用者事實。
- 現有 clarification test 可確認問題對應當下 missing fields，但沒有驗證曾問過
  而尚未回答的欄位不得被填入，也沒有重複提問反例。
- `test_does_not_guess_unsupported_facts` 只確認未產生 `confirmed_cause`，未驗證
  problem-layer slots 不得由 assistant/system 文字推導。
- `test_service_does_not_persist_history` 只 monkeypatch `builtins.open`；即使未來
  新增 SQLAlchemy repository write，此測試仍可能通過，尚不足以證明 backend
  無 history persistence。
- 實作證據：`.devflow/evidence/o04/e02-problem-determination-clarification.md`。
