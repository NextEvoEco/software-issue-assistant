# 任務：實作問題判定與澄清

**識別碼：** o04/t02-problem-determination-clarification
**檔案：** `.devflow/tasks/o04/t02-problem-determination-clarification.md`
**Objective 參考：** `.devflow/objective/o04-issue-trace-conversation.md`
**相依任務：** `o04/t01-conversation-contract`
**複雜度：** L
**預估時間：** 1.5 天
**狀態：** pending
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

- [ ] 完整、不完整、模糊及多輪補充案例得到預期判定。
- [ ] clarification questions 對應缺少資訊，取得最小上下文後停止追問。
- [ ] unsupported assumptions 與 backend history persistence 均有禁止性測試。

## 7. 測試計畫

```text
pytest problem-determination and clarification tests
```

## 8. 備註

若 provider 或 context-window 策略未定義，另開 technical interview。
