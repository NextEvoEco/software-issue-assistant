# UI Requirements - Software Issue Assistant

**文件建立日期：** 2026-08-14  
**最後更新：** 2026-08-25  
**用途：** 作為 `docs/design/` 原型、共享 UI 元件規格與後續前端實作的索引文件。  
**目前設計系統來源：** `docs/design/ui-components.md`

---

## 總覽

- **總功能需求數：** 42 個，範圍涵蓋 `AUTH-*`, `SETTINGS-*`, `FILES-*`, `SEARCH-*`, `FEEDBACK-*`。
- **UI 相關功能數：** 36 個。
- **根目錄 HTML 設計檔：** 16 個，包含頁面原型、元件展示與索引。
- **繁體中文設計檔：** `docs/design/zh-tw/*.html`。
- **共享設計系統：** 已整合到 `docs/design/ui-components.md`，包含色彩、排版、間距、CSS 變數、WCAG 2.1 AA、響應式規則與互動模式；`components.html` 集中呈現原先預計拆分為 `docs/design/tokens/*.html` 的所有元件樣式。
- **已修正命名：** `settings_components.html` 已改為 `personal_settings.html`。
- **不存在但舊文件曾引用的路徑：** `docs/design/uploads/personal_settings.html`, `docs/design/uploads/file_upload.html`, `docs/design/uploads/issue_trace_search.html`（已移至根目錄）。

---

## 優先級

| 優先級 | 模組 | 依賴關係 | 設計狀態 |
| --- | --- | --- | --- |
| P0 | 認證與帳號管理 | 基礎層 | 已有主要原型 |
| P1 | 個人化設定 | 依賴 P0 | 已更新為 `personal_settings.html` |
| P2 | 檔案管理 | 依賴 P0 | 已有主要原型 |
| P3 | 搜尋與問答 | 依賴 P2 | 已有元件與 Trace Tree 原型 |
| P4 | 知識回饋 | 依賴 P3 | 已有主要原型 |
| DS | 共享 UI 設計系統 | 全域 | 已建立 `ui-components.md` 與 `components.html` |

---

## 共享 UI 設計系統

`docs/design/ui-components.md` 是目前共享 UI 設計要求的主文件，取代舊版中列為缺失的以下文件：

- `design-system.md`
- `design-tokens.md`
- `accessibility-guidelines.md`
- `responsive-breakpoints.md`
- `interaction-patterns.md`

該文件已包含：

- 色彩與語意色規則
- 排版階層與多語系字型 fallback
- 4px spacing scale 與主要元件尺寸
- CSS variables
- WCAG 2.1 AA 合規要求
- Desktop / tablet / mobile 響應式規則
- Navigation、Save flow、Unsaved changes、Upload、Table、Trace Tree、Evidence citation、Feedback、Language、Theme 互動模式

---

## P0 認證與帳號管理

### 已有設計

| 設計 | 路徑 | 對應需求 | 狀態 |
| --- | --- | --- | --- |
| Login | `docs/design/login.html` | AUTH-001 | 完成 |
| Logout Confirmation | `docs/design/logout_confirmation.html` | AUTH-002 | 完成 |
| Account Locked | `docs/design/account_locked.html` | AUTH-004 | 完成 |
| User Management | `docs/design/user_management.html` | AUTH-006, AUTH-009, AUTH-010, AUTH-011 | 完成 |
| Audit Log | `docs/design/audit_log.html` | AUTH-007 | 完成 |
| SMTP Settings | `docs/design/smtp_settings.html` | AUTH-008 | 完成 |
| Forbidden | `docs/design/forbidden.html` | AUTH-011 | 完成 |

### 補強需求

- 角色權限矩陣需在 `user_management.html` 或後續 admin permissions 原型中呈現。
- 矩陣至少顯示 Role x Permission，包含 admin、manager、support engineer、viewer 角色。
- 權限狀態不可只用顏色表示，需搭配文字、圖示或 ARIA 狀態。

---

## P1 個人化設定

### 已有設計

| 設計 | 路徑 | 對應需求 | 狀態 |
| --- | --- | --- | --- |
| Personal Settings | `docs/design/personal_settings.html` | SETTINGS-001 到 SETTINGS-007 | 完成 |

### `personal_settings.html` 實際成果

- 個人資料：display name、email。
- 頭像上傳：拖放/點擊上傳、5 MB 限制提示、上傳進度。
- 語言選擇：支援 English、繁體中文、简体中文、日本語、한국어、Français、Español、Русский、العربية。
- 阿拉伯文：語言選項使用 RTL 顯示規則，後續產品實作需支援 `dir="rtl"`。
- 主題選擇：Light、Dark、System。
- System theme：需求要求即時監聽 OS theme 變更並更新預覽。
- 儲存狀態：成功、失敗、取消、未儲存變更。
- 未儲存變更警告：離開 dirty page 時需提供 Save changes、Discard changes、Stay on page。

### 設計要求

- 語言切換套用到產品 UI 文字、日期格式、空狀態、驗證訊息與通知文字。
- 語言選擇器需 keyboard accessible，視覺選中狀態需與 `aria-checked` 同步。
- 所有語言名稱需避免裁切；mobile 下語言選項單欄排列。

---

## P2 檔案管理

### 已有設計

| 設計 | 路徑 | 對應需求 | 狀態 |
| --- | --- | --- | --- |
| Upload Progress | `docs/design/upload_progress.html` | FILES-001, FILES-002, FILES-003, FILES-005 | 完成 |
| File List | `docs/design/file_list.html` | FILES-007, FILES-008 | 完成 |

### 設計要求

- 檔案上傳需呈現 Upload、Parsing、Indexing、Ready 階段。
- Ready for Search 需顯示 RAG 15 欄位覆蓋度。
- RAG 欄位需固定分為 `Problem Profile`、`Cause & Scope`、`Resolution`。
- 已解析/符合欄位使用成功狀態，缺失/不符合欄位使用中性狀態，且不可只靠顏色表示。
- 大表格與檔案清單在 tablet/mobile 可水平捲動，不得壓縮到文字重疊。
- File List 不顯示固定右側 file detail；點擊或鍵盤選取某一筆檔案後，才從右側滑出該筆檔案明細 drawer。
- File List 明細 drawer 需包含檔案 metadata、RAG field coverage、處理時間軸與刪除操作，並可用關閉按鈕、遮罩或 Escape 收起。

---

## P3 搜尋與問答

### 已有設計

| 設計 | 路徑 | 對應需求 | 狀態 |
| --- | --- | --- | --- |
| Issue Trace Chat | `docs/design/issue_trace_chat.html` | SEARCH-002, SEARCH-004, SEARCH-005, SEARCH-006, FEEDBACK-003, FEEDBACK-004, FEEDBACK-006 | 完成 |
| Trace Tree | `docs/design/trace_tree.html` | SEARCH-005, SEARCH-006, SEARCH-007 | 完成 |

### 設計要求

- 澄清問題不限制輪數，優先確保問題判定品質。
- 信心度以平均相似度呈現，建議門檻為 `0.8` 高、`0.6` 中；低於 `0.6` 顯示低信心警告。
- 結構化答案卡需沿用 RAG 15 欄位三分類。
- Trace Tree 節點需可展開/收合，並顯示來源與相似度。
- 證據引用需支援點擊展開，內容至少包含 source title、field、excerpt、similarity。
- 無結果狀態需提供上傳文件、修改搜尋詞、新問題補充票入口。
- `New Issue` 是從 Issue Trace Chat 建立 feedback/issue 紀錄的主要入口。

---

## P4 知識回饋

### 已有設計

| 設計 | 路徑 | 對應需求 | 狀態 |
| --- | --- | --- | --- |
| Chat History | `docs/design/chat_history.html` | FEEDBACK-001, FEEDBACK-002 | 完成 |
| Feedback History | `docs/design/feedback_history.html` | FEEDBACK-005, FEEDBACK-008 | 完成 |

### 設計要求

- 評分面板需支援星等評分、快速標籤、評論與提交禁用狀態。
- AI 自評卡需呈現 grounding、completeness、actionability 等維度與總分。
- Chat History 需針對已完成 chat 的 Answer Rating 進行統計分析，包含平均評分、評分完成數、低分數量、New Issue 建立數、維度分數、趨勢、常見標籤與待審查佇列。
- `New Issue` 流程需由 `docs/design/issue_trace_chat.html` 觸發，所有已登入使用者皆可建立，不限管理員。
- 新問題建立流程需記錄建立者、Issue ID、Issue 摘要、狀態與 Problem Trace 欄位數量。
- Feedback History 列表需顯示每筆紀錄的建立者姓名、Issue ID、Issue 摘要、狀態與已擷取欄位數量；列表不顯示 category 與 source，並支援以建立者、欄位數量與狀態篩選。
- 點擊或鍵盤選取某一筆 feedback 後，才從右側滑出該筆 feedback 的明細 drawer；drawer 可用關閉按鈕、遮罩或 Escape 收起，且不得造成表格欄位擠壓。
- Feedback 明細 drawer 的欄位區需以 RAG field coverage 呈現，包含 `x / 15 fields are populated`、進度條、三分類與已填/未填欄位 chip。
- Feedback 明細資訊需沿用 New Issue 表單結構，以唯讀 input/textarea 顯示使用者建立 New Issue 時輸入的內容。
- FEEDBACK-006 的 RAG 欄位勾選需沿用 `Problem Profile`、`Cause & Scope`、`Resolution` 三分類。
- 建立 enrichment ticket 前需有最終確認對話，避免誤提交。

---

## RAG 15 欄位

設計時需保留以下結構化欄位，並在答案、檔案詳情、上傳完成狀態與回饋流程中使用一致視覺表示。

### Problem Profile

1. `problem_description` - 問題描述
2. `observed_symptoms` - 觀察到的症狀
3. `problem_determination_method` - 問題判定方法
4. `special_environment` - 特殊環境
5. `dependencies` - 依賴項

### Cause & Scope

6. `suspected_cause` - 懷疑原因
7. `confirmed_cause` - 確認原因
8. `affected_version` - 受影響版本
9. `impact` - 影響範圍
10. `missing_information` - 缺失資訊

### Resolution

11. `solution` - 解決方案
12. `workaround` - 暫行方案
13. `verification` - 驗證
14. `fixed_version` - 修復版本
15. `decision` - 決策備註

---

## 設計檔案索引

### 核心頁面與元件

- `docs/design/App.html`
- `docs/design/login.html`
- `docs/design/logout_confirmation.html`
- `docs/design/account_locked.html`
- `docs/design/forbidden.html`
- `docs/design/user_management.html`
- `docs/design/audit_log.html`
- `docs/design/smtp_settings.html`
- `docs/design/personal_settings.html`
- `docs/design/upload_progress.html`
- `docs/design/file_list.html`
- `docs/design/issue_trace_chat.html`
- `docs/design/trace_tree.html`
- `docs/design/chat_history.html`
- `docs/design/feedback_history.html`
- `docs/design/components.html`

### 設計系統與審查

- `docs/design/ui-components.md`
- `docs/design/components.html`
- `docs/design/ui-requirements.md`
- `docs/design/ui-review.md`

### 繁體中文設計

- `docs/design/zh-tw/user_management.html`
- `docs/design/zh-tw/smtp_settings.dc.html`
- `docs/design/zh-tw/auth_screens.dc.html`
- `docs/design/zh-tw/audit_log.dc.html`

---

## TODO 項目

| ID | 狀態 | 項目 | 建議位置 | 目前缺口 | 驗收重點 |
| --- | --- | --- | --- | --- | --- |
| TODO-UI-001 | 未實現 | 角色權限矩陣 | `user_management.html` 或新 admin permissions 原型 | 目前只有使用者列表與角色欄位，尚未呈現 Role x Permission matrix。 | 需顯示 admin、manager、support engineer、viewer 對各權限的允許/禁止狀態；狀態不可只靠顏色，需搭配文字、圖示或 ARIA；矩陣可用鍵盤操作。 |
| TODO-UI-002 | 未實現 | 證據引用展開 | `issue_trace_chat.html` 或 `trace_tree.html` | `trace_tree.html` 已有 reasoning path 與 similarity score，但尚未提供 evidence citation 展開區。 | 點擊或鍵盤可展開/收合引用；展開內容至少包含 source title、field、excerpt、similarity；焦點狀態與 `aria-expanded` 需同步。 |
| TODO-UI-003 | 未實現 | New Issue 建立前最終確認 | `issue_trace_chat.html` | New Issue modal 可直接 Create Issue，尚未有送出前確認對話。 | Create Issue 前需顯示確認 dialog，包含 Issue 摘要、建立者、已填欄位數、確認與取消操作；取消需回到 New Issue modal 並保留輸入內容。 |
| TODO-UI-004 | 待修正 | 舊上傳頁連結 | `issue_trace_chat.html` | No results 狀態中仍可見舊 `file_upload.html` 連結字串，目前根目錄頁面為 `upload_progress.html`。 | 所有上傳入口需連到 `docs/design/upload_progress.html`；不得保留 `file_upload.html` 死連結。 |

---

## Claude Design 讀取順序

1. `docs/design/ui-requirements.md`
2. `docs/design/ui-components.md`
3. `docs/design/components.html`
4. 相關 `docs/design/*.html` 原型
5. `docs/formulation/goals/g00-product-goals-roadmap.md` 若需要追溯產品目標

---

## 更新紀錄

- 2026-08-25：建立繁體中文 `ui-components.md` 作為共享設計系統要求。
- 2026-08-25：新增 `components.html` 集中展示 Button、Input、Modal、Toast、Table、Card、Badge、Progress、Loader、Navigation、Language、Upload、Trace Tree、Feedback 等元件，替代原先預計的 `docs/design/tokens/*.html`。
- 2026-08-25：將 `settings_components.html` 改名為 `personal_settings.html`。
- 2026-08-25：更新個人設定語言支援為英文、繁中、簡中、日文、韓文、法文、西班牙文、俄文、阿拉伯文。
- 2026-08-25：移除舊文件中不存在的 `uploads/*` 路徑作為完成設計來源的引用。
- 2026-08-25：更新 Feedback History 為所有已登入使用者可建立的 Issue Trace Chat / New Issue 歷史紀錄，列表僅顯示建立者姓名、Issue 資訊、欄位數量與狀態，點選紀錄後才由右側 drawer 顯示 RAG field coverage 與 New Issue 輸入內容。
- 2026-08-25：將原回饋面板頁改為 `chat_history.html`，用於已完成 chat 的 Answer Rating 統計分析。
- 2026-08-25：移除獨立 File Detail 頁，File List 改為點選檔案列後以右側 drawer 顯示檔案明細、RAG field coverage 與處理時間軸。
