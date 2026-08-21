# UI 需求彙整 — Software Issue Assistant (g00)

**文件建立日期：** 2026-08-14  
**基礎來源：** docs/formulation/goals/g00-product-goals-roadmap.md  
**用途：** 為 Claude Design 提供清晰的 UI 設計需求清單

---

## 📋 總覽

- **總功能需求數：** 42 個（AUTH-001 ~ FEEDBACK-008）
- **UI 相關功能數：** 36 個（涵蓋所有用戶面向模組）
- **已有設計項目：** 28 個（已對照 `docs/design/*.html`）
- **待完成設計項目：** 共享設計系統文件與少數補強 TODO（詳見下方 TODO）

---

## 🎯 優先級別

| 優先級 | 模組               | 依賴關係 | 預計工作 |
| ------ | ------------------ | -------- | -------- |
| 🔴 P0   | **認證與帳號管理** | 基礎層   | 4 週     |
| 🟠 P1   | **個人化設定**     | 依賴 P0  | 3 週     |
| 🟡 P2   | **檔案管理**       | 依賴 P0  | 4 週     |
| 🟢 P3   | **搜尋與問答**     | 依賴 P2  | 5 週     |
| 🔵 P4   | **知識回饋**       | 依賴 P3  | 4 週     |

---

## 🔴 P0: 認證與帳號管理 (AUTH)

### 核心需求
- **總需求數：** 11 (AUTH-001 ~ AUTH-011)
- **UI 相關數：** 8 個
- **設計來源：** g00 § 3.1 認證與存取控制

### UI 設計檢查清單

#### 已有設計
- [x] **Login 頁面** (`docs/design/login.html`)
  - 功能：AUTH-001
  - 狀態：完成 ✅
  
- [x] **User Management** (`docs/design/user_management.html`)
  - 功能：AUTH-006, AUTH-009, AUTH-010, AUTH-011
  - 導航：左側 User Management 功能按鈕只在目前使用者角色為 `admin` 時顯示
  - 繁體中文版本：`docs/design/zh-tw/user_management.html`
  - 狀態：完成 ✅

- [x] **Logout Confirmation 頁面** (`docs/design/logout_confirmation.html`)
  - 功能：AUTH-002
  - 包含：登出確認對話、目前工作階段結束提示、未儲存內容可能遺失提示、取消與確認登出操作
  - 繁體中文版本：`docs/design/zh-tw/auth_screens.dc.html`
  - 狀態：完成 ✅

- [x] **Account Locked 頁面** (`docs/design/account_locked.html`)
  - 功能：AUTH-004
  - 包含：帳號、鎖定時間、失敗次數、預計解鎖時間、返回登入與聯繫管理員操作
  - 繁體中文版本：`docs/design/zh-tw/auth_screens.dc.html`
  - 狀態：完成 ✅

- [x] **Forbidden 頁面** (`docs/design/forbidden.html`)
  - 功能：AUTH-011
  - 包含：403 未授權訊息、所需角色、目前角色、返回上一頁與聯繫管理員操作
  - 繁體中文版本：`docs/design/zh-tw/auth_screens.dc.html`
  - 狀態：完成 ✅

- [x] **稽核日誌查看頁面** (`docs/design/audit_log.html`)
  - 功能：AUTH-007
  - 繁體中文版本：`docs/design/zh-tw/audit_log.dc.html`
  - 需求：
    - 日誌列表（時間戳、使用者、操作類型、結果）
    - 時間範圍篩選（90 天內）
    - 操作類型篩選（登入、帳號變更、權限異動）
    - 使用者篩選
    - 左側功能按鈕列
    - 87 筆示範資料
  - 優先級：🔴 高
  - 狀態：完成 ✅

- [x] **SMTP 設定頁面** (`docs/design/smtp_settings.html`)
  - 功能：AUTH-008
  - 繁體中文版本：`docs/design/zh-tw/smtp_settings.dc.html`
  - 需求：
    - SMTP 參數輸入表單（主機名、埠、使用者名稱、密碼）
    - 連線測試按鈕
    - TLS/SSL 選擇
    - 成功/失敗狀態提示
    - 左側 Admin 專屬功能按鈕
  - 優先級：🔴 高
  - 狀態：完成 ✅

#### 待建立設計
目前無 P0 頁面設計待建立。

### 視覺元件需求
- TODO：角色權限矩陣 UI 表示（table/matrix 展示 role × permission）
- ✅ 帳號狀態徽章（active/inactive/disabled/locked，`docs/design/user_management.html`）
- ✅ 登出確認對話（`docs/design/logout_confirmation.html`）
- ✅ 帳號鎖定提示（`docs/design/account_locked.html`）
- ✅ 403 未授權頁（`docs/design/forbidden.html`）
- ✅ 帳號建立 Modal 表單（`docs/design/user_management.html`）
- ✅ 密碼重設確認對話（`docs/design/user_management.html`）

---

## 🟠 P1: 個人化設定 (SETTINGS)

### 核心需求
- **總需求數：** 7 (SETTINGS-001 ~ SETTINGS-007)
- **UI 相關數：** 7 個
- **設計來源：** g00 § 3.2 個人化與設定

### UI 設計檢查清單

#### 已有設計
- [x] **Personal Settings 頁面** (`docs/design/uploads/personal_settings.html`)
  - 功能：SETTINGS-001, 002, 003, 004, 005, 006, 007
  - 狀態：完成 ✅

- [x] **頭像上傳區域** (`docs/design/settings_components.html`)
  - 功能：SETTINGS-003
  - 包含：拖放/點擊上傳、檔案預覽、移除按鈕、5MB 限制提示、上傳進度條
  - 狀態：完成 ✅

- [x] **語言選擇器** (`docs/design/settings_components.html`)
  - 功能：SETTINGS-004
  - 包含：語言選項、選中狀態、字體提示
  - 狀態：完成 ✅

- [x] **主題選擇器** (`docs/design/settings_components.html`)
  - 功能：SETTINGS-005
  - 包含：light / dark / system 選項與選中狀態
  - 狀態：完成 ✅

- [x] **保存狀態 Toast** (`docs/design/settings_components.html`)
  - 功能：SETTINGS-006
  - 包含：儲存成功、儲存失敗、取消狀態與自動消失
  - 狀態：完成 ✅

#### 待建立設計
目前無 P1 頁面設計待建立。

### 視覺元件需求
- TODO：未儲存變更警告 Modal
- TODO：系統主題變更即時監聽反饋
- ✅ 頭像上傳進度條（`docs/design/settings_components.html`）

---

## 🟡 P2: 檔案管理 (FILES)

### 核心需求
- **總需求數：** 8 (FILES-001 ~ FILES-008)
- **UI 相關數：** 8 個
- **設計來源：** g00 § 3.3 檔案上傳與管理

### UI 設計檢查清單

#### 已有設計
- [x] **File Upload 頁面** (`docs/design/uploads/file_upload.html`)
  - 功能：FILES-001, 002, 003, 005
  - 新版整合頁：`docs/design/upload_progress.html`
  - 包含：拖放/點選上傳區、Upload Queue、上傳佇列項目操作、Ready for Search 欄位覆蓋度
  - 狀態：完成 ✅
  
- [x] **File List 頁面** (`docs/design/file_list.html`)
  - 功能：FILES-007, FILES-008
  - 包含：檔案清單、搜尋/篩選、單點檔案後於右側呈現檔案詳情資訊
  - 導航：所有新版頁面的左側 Files 按鈕均指向 `docs/design/file_list.html`
  - RAG 欄位：右側詳情以 `Problem Profile`、`Cause & Scope`、`Resolution` 三分類列出完整 15 欄位；符合/已解析為綠色，缺失/不符合為灰色
  - 狀態：完成 ✅

- [x] **上傳進度卡** (`docs/design/upload_progress.html`)
  - 功能：FILES-002, FILES-003, FILES-005
  - 包含：檔名、大小、進度百分比、Upload / Parsing / Indexing / Ready 四階段、錯誤狀態、取消、移除、欄位顯示/隱藏
  - Ready 狀態：`Ready for Search` 下方以同一套三分類呈現 15 欄位覆蓋度，例如 `7 / 15 fields parsed`
  - 狀態：完成 ✅

- [x] **檔案詳情頁** (`docs/design/file_detail.html`)
  - 功能：FILES-008
  - 包含：基本資訊、RAG 欄位覆蓋度、處理時間軸、刪除確認
  - RAG 欄位：以三分類列出完整 15 欄位；範例使用部分符合狀態（8 / 15），避免全符合樣本誤導
  - 狀態：完成 ✅

- [x] **解析失敗提示** (`docs/design/upload_progress.html`)
  - 功能：FILES-005
  - 包含：不支援格式錯誤、失敗原因、重試操作
  - 狀態：完成 ✅

#### 待建立設計
目前無 P2 頁面設計待建立。

### 視覺元件需求
- ✅ 大檔案上傳進度分段展示（`docs/design/upload_progress.html`）
- ✅ Ready for Search 的三分類欄位覆蓋度（`docs/design/upload_progress.html`）
- ✅ 已解析欄位的三分類可視化標籤（`docs/design/file_detail.html`、`docs/design/file_list.html`）
- ✅ 欄位符合/缺失狀態色彩：綠色代表符合或已解析，灰色代表不符合或缺失
- ✅ 檔案刪除確認流程（`docs/design/file_detail.html`）

---

## 🟢 P3: 搜尋與問答 (SEARCH)

### 核心需求
- **總需求數：** 8 (SEARCH-001 ~ SEARCH-008)
- **UI 相關數：** 8 個
- **設計來源：** g00 § 3.4 搜尋與問答

### 重要設計決策（來自 i00 訪談）
- ✅ 澄清問題無輪數限制（質量優先）
- ✅ 信心度評分基於平均相似度 (0.8/0.6 閾值)
- ✅ 低信心度 (< 0.6) 顯示警告
- ✅ RAG 15 個欄位用於答案結構，並依 `Problem Profile`、`Cause & Scope`、`Resolution` 三分類呈現

### UI 設計檢查清單

#### 已有設計
- [x] **Issue Trace Search 對話界面** (`docs/design/uploads/issue_trace_search.html`)
  - 功能：SEARCH-001, 005, 008
  - 狀態：完成 ✅

- [x] **澄清問題卡** (`docs/design/search_components.html`)
  - 功能：SEARCH-002
  - 包含：問題文本、快速選項、提交 / 跳過、分支追問示意
  - 狀態：完成 ✅

- [x] **結構化答案卡** (`docs/design/search_components.html`)
  - 功能：SEARCH-004, SEARCH-005, SEARCH-006
  - 包含：RAG 欄位展示、引用、信心度、低信心狀態
  - RAG 欄位應沿用三分類與綠/灰覆蓋狀態
  - 狀態：完成 ✅

- [x] **Trace Tree 視覺化** (`docs/design/trace_tree.html`)
  - 功能：SEARCH-007
  - 包含：樹狀推理路徑、展開 / 收合、來源與相似度
  - 狀態：完成 ✅

- [x] **無結果狀態** (`docs/design/trace_tree.html`, `docs/design/uploads/issue_trace_search.html`)
  - 功能：SEARCH-005
  - 包含：找不到資料提示、上傳文件、修改搜尋詞、新問題補充票入口
  - 狀態：完成 ✅

- [x] **低信心度警告** (`docs/design/search_components.html`, `docs/design/trace_tree.html`)
  - 功能：SEARCH-006
  - 包含：信心度百分比、視覺警告、相似度閾值說明、原始文件操作
  - 狀態：完成 ✅

#### 待建立設計
目前無 P3 頁面設計待建立。

### 視覺元件需求
- ✅ 澄清問題的分支邏輯動態表示（`docs/design/search_components.html`）
- TODO：證據引用的點擊展開效果
- ✅ 對話歷史的滾動加載版型（`docs/design/uploads/issue_trace_search.html`）
- ✅ 答案信心度的視覺化（`docs/design/search_components.html`）
- ✅ 片段相似度分數徽章（`docs/design/trace_tree.html`）

---

## 🔵 P4: 知識回饋 (FEEDBACK)

### 核心需求
- **總需求數：** 8 (FEEDBACK-001 ~ FEEDBACK-008)
- **UI 相關數：** 8 個
- **設計來源：** g00 § 3.5 知識回饋

### 重要設計決策（來自 i00 訪談）
- ✅ 新問題自動建立補充票（enrichment ticket）
- ✅ 補充票記錄新增的 RAG 欄位資訊
- ✅ 自動豐富知識庫（self-improvement loop）

### UI 設計檢查清單

#### 已有設計
- [x] **評分面板** (`docs/design/feedback_panel.html`)
  - 功能：FEEDBACK-001, FEEDBACK-002, FEEDBACK-003
  - 包含：星等評分、快速標籤、評論欄位、提交禁用狀態
  - 狀態：完成 ✅

- [x] **AI 自評卡** (`docs/design/feedback_panel.html`)
  - 功能：FEEDBACK-004
  - 包含：5 個自評維度、分數視覺化、總分
  - 狀態：完成 ✅

- [x] **新問題建立 Modal** (`docs/design/feedback_panel.html`, `docs/design/uploads/issue_trace_search.html`)
  - 功能：FEEDBACK-006
  - 包含：來源查詢、相關答案、Problem Trace 欄位、RAG 欄位勾選、提交操作
  - RAG 欄位勾選需沿用三分類，方便標記補充資料屬於問題描述、原因範圍或解法驗證
  - 狀態：完成 ✅

- [x] **建立成功確認** (`docs/design/uploads/issue_trace_search.html`)
  - 功能：FEEDBACK-007
  - 包含：建立成功 Toast、新問題 ID、返回目前流程
  - 狀態：完成 ✅

- [x] **回饋歷史檢視** (`docs/design/feedback_history.html`)
  - 功能：FEEDBACK-005, FEEDBACK-008
  - 包含：回饋記錄列表、篩選、搜尋、展開詳情、AI 自評詳情、分頁
  - 狀態：完成 ✅

#### 待建立設計
目前無 P4 頁面設計待建立。

### 視覺元件需求
- ✅ 評分按鈕的設計決策（星等 / 半星，`docs/design/feedback_panel.html`）
- ✅ 快速標籤的預設選項集合（`docs/design/feedback_panel.html`）
- ✅ AI 自評各維度的視覺化風格統一性（`docs/design/feedback_panel.html`）
- ✅ Problem Trace 欄位與原始 15 欄的映射視覺化（`docs/design/uploads/issue_trace_search.html`）
- TODO：回饋提交前的最終確認對話

---

## 📦 共享 UI 元件庫

### 核心元件（需設計系統規範）

| 元件                                                      | 設計狀態   | 檔案位置                                                                       | 相關功能                           |
| --------------------------------------------------------- | ---------- | ------------------------------------------------------------------------------ | ---------------------------------- |
| **Button** (Normal / Hover / Active / Disabled / Loading) | TODO       | `docs/design/tokens/buttons.html`                                              | 全局                               |
| **Input 欄位** (Text / Password / Email / Textarea)       | TODO       | `docs/design/tokens/inputs.html`                                               | SETTINGS-002, FEEDBACK-003         |
| **Modal / Dialog**                                        | 🟡 部分已有 | `docs/design/logout_confirmation.html`; TODO：`docs/design/tokens/modals.html` | AUTH-002, FEEDBACK-006             |
| **Toast / Notification**                                  | TODO       | `docs/design/tokens/toasts.html`                                               | SETTINGS-006                       |
| **Table / List**                                          | TODO       | `docs/design/tokens/tables.html`                                               | AUTH-009, FEEDBACK-008             |
| **Card**                                                  | TODO       | `docs/design/tokens/cards.html`                                                | SEARCH-004, FEEDBACK-001           |
| **Badge / Tag**                                           | TODO       | `docs/design/tokens/badges.html`                                               | FILES-005, FILES-007, FEEDBACK-002 |
| **Progress Bar / Ring**                                   | TODO       | `docs/design/tokens/progress.html`                                             | FILES-003, FEEDBACK-004            |
| **Loader / Skeleton**                                     | TODO       | `docs/design/tokens/loaders.html`                                              | SEARCH-005 (answering)             |

### 設計系統文件（待建立）

- TODO：`docs/design/design-system.md` — 完整規範（色彩、排版、間距、陰影、圓角等）
- TODO：`docs/design/accessibility-guidelines.md` — WCAG 2.1 AA 合規要求
- TODO：`docs/design/responsive-breakpoints.md` — 各裝置響應式規則
- TODO：`docs/design/interaction-patterns.md` — 常見互動（展開、拖放、滾動加載等）
- TODO：`docs/design/design-tokens.md` — CSS 變數定義

---

## 🔗 RAG 15 欄位快速參考

設計時需保留以下結構化欄位在答案、檔案詳情、上傳完成狀態和回饋中的可視化表示。欄位需分成三個 category；符合/已解析欄位用綠色，不符合/缺失欄位用灰色。

**Problem Profile**
1. **problem_description** — 問題描述
2. **observed_symptoms** — 觀察到的症狀
3. **problem_determination_method** — 問題判定方法
4. **special_environment** — 特殊環境
5. **dependencies** — 依賴項

**Cause & Scope**
6. **suspected_cause** — 懷疑原因
7. **confirmed_cause** — 確認原因
8. **affected_version** — 受影響版本
9. **impact** — 影響範圍
10. **missing_information** — 缺失資訊

**Resolution**
11. **solution** — 解決方案
12. **workaround** — 暫行方案
13. **verification** — 驗證
14. **fixed_version** — 修復版本
15. **decision** — 決策備註

**用於：**
- SEARCH-004 結構化答案卡（顯示已填充欄位）
- SEARCH-007 Trace Tree（樹形展示推理路徑）
- FILES-005 上傳完成 Ready for Search（以相同分組標記欄位覆蓋度）
- FILES-007 檔案列表右側詳情（以相同分組標記欄位覆蓋度）
- FILES-008 檔案詳情（以相同分組標記欄位覆蓋度）
- FEEDBACK-006 新問題 Modal（勾選補充的欄位）

---

## 📅 工作建議

### 第一批（P0 認證）- 第 1-4 週
1. Logout 確認 Modal（已完成，`docs/design/logout_confirmation.html`）
2. 稽核日誌查看頁面（已完成）
3. SMTP 設定頁面（已完成）
4. 帳號相關視覺元件（部分完成；帳號鎖定 `docs/design/account_locked.html`、403 `docs/design/forbidden.html`；TODO：角色權限矩陣）

### 第二批（P1 設定）- 第 5-7 週
1. 頭像上傳區域（已完成）
2. 語言 & 主題選擇器（已完成）
3. 保存狀態 Toast（已完成）
4. 設定頁面完善（已完成；TODO：未儲存變更警告與系統主題監聽）

### 第三批（P2 檔案）- 第 8-11 週
1. 上傳進度卡（已完成）
2. 檔案詳情頁（已完成）
3. 解析失敗提示（已完成）

### 第四批（P3 搜尋）- 第 12-16 週
1. 澄清問題卡（已完成）
2. 結構化答案卡（已完成；TODO：證據引用點擊展開）
3. Trace Tree 視覺化（已完成）

### 第五批（P4 回饋）- 第 17-20 週
1. 評分面板（已完成）
2. AI 自評卡（已完成）
3. 新問題建立 Modal（已完成；TODO：回饋提交前最終確認對話）

### 設計系統（平行進行）
- TODO：色彩、排版、間距 token
- TODO：共享元件庫（Button、Input、Modal、Toast 等）
- TODO：無障礙規範

---

## 📞 與 Claude Design 配合

**Claude Design 讀取順序：**
1. 本檔案（ui-requirements.md）— 快速理解全景和優先級
2. g00-product-goals-roadmap.md § 3 — 功能詳細需求
3. 現有設計檔案（docs/design/*） — 風格參考和設計決策
4. 15 欄位說明（本檔案）— 答案結構設計

**交付物：**
- 創建 HTML/Figma 設計檔案
- 更新本檔案中的「✅ 已有設計」欄位
- 標記依賴和相互引用

---

**最後更新：** 2026-08-21  
**維護者：** Product Goals (g00)


