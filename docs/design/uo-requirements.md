# UO Requirements - Audit Log Viewer

## Scope

稽核日誌查看頁面的英文設計檔案是 `docs/design/audit_log.html`，繁體中文設計檔案是 `docs/design/zh-tw/audit_log.dc.html`。

這份文件修正先前將稽核日誌查看頁面指向 `docs/design/admin/audit_log_viewer.html` 的描述；目前應以 `docs/design/audit_log.html` 與 `docs/design/zh-tw/audit_log.dc.html` 作為設計來源。

## UI Requirements

- 頁面必須呈現稽核日誌查看介面，標題為「稽核日誌」，副標示意系統操作記錄與 90 天保留期。
- 頁面必須像 `docs/design/user_management.html` 一樣具備左側功能按鈕列，用於維持後台功能頁面的共同導覽型態。
- 左側功能列必須能標示目前所在頁面為稽核日誌。
- 頁面必須提供「匯出 CSV」操作。
- 頁面必須提供時間範圍、操作類型、使用者、結果篩選，以及重設篩選操作。
- 表格欄位必須包含時間戳、使用者、操作類型、詳情、IP 位址、結果。

## Demo Data Requirements

- `docs/design/audit_log.html` 與 `docs/design/zh-tw/audit_log.dc.html` 必須包含示範資料，不可只呈現空白狀態。
- 示範資料必須包含 87 筆稽核日誌記錄。
- 預設「最近 7 天」篩選下必須能看到示範資料。
- 示範資料須涵蓋登入、登出、帳號變更、權限異動、檔案上傳、檔案刪除等操作類型。
- 示範資料須同時包含成功與失敗結果。

## Reference Handling

使用者提供的截圖只作為視覺與資料呈現參考；實際規格以本文件、`docs/design/audit_log.html` 與 `docs/design/zh-tw/audit_log.dc.html` 為準。

