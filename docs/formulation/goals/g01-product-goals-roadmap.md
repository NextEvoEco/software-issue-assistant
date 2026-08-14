# Goal: Software Issue Assistant — 完整產品路線圖與目標

**ID:** g01-product-goals-roadmap  
**Track:** requirement + technical  
**Date:** 2026-08-14  
**Status:** draft  
**Version:** Comprehensive Roadmap v1.0  

---

## 1. 產品願景

**Software Issue Assistant** 是一個 AI 輔助的軟體支援諮詢系統，專為現場應用工程師（FAE）、客戶技術支援（CTS）和技術支援工程師設計。

系統透過以下核心能力，將問題診斷、知識檢索和迭代回饋整合成一個統一的工作流程：
- **以問題為中心的檢索**：根據使用者提出的具體支援問題進行精準檢索
- **有證據支持的答案**：每個答案都配備結構化欄位、引用來源和可追溯證據
- **診斷推理保存**：完整記錄對話流程、澄清過程和問題演變
- **預設引用和可追溯性**：所有答案、回饋、新問題建立都保留來源連結

---

## 2. 技術堆疊基線 (G01 - Technical Stack)

### 已確認的技術方向

| 層級           | 技術                  | 決策                                                                  |
| -------------- | --------------------- | --------------------------------------------------------------------- |
| **前端**       | React + TypeScript    | SPA 架構，不進行伺服器渲染                                            |
| **後端**       | Python 3.12 + FastAPI | REST API 架構                                                         |
| **向量檢索**   | ChromaDB              | 本地優先、可擴展的向量存儲                                            |
| **結構化儲存** | SQLite                | 應用程式資料、元資料、稽核日誌                                        |
| **AI & 嵌入**  | OpenAI API            | 預設 LLM 和嵌入模型提供商                                             |
| **開發模式**   | 本地優先              | 從 ADC 文件重建、`.adc/`、`AGENTS.md`、`CLAUDE.md` 存在於本地開發分支 |

### 預期的主要程式碼區域

**前端：**
- 應用程式外殼與導航
- 登入 / 登出 / 工作階段管理
- 個人設定頁面（語言、主題、頭像）
- 檔案上傳頁面與拖放界面
- 檔案列表與處理狀態顯示
- Issue Trace Search 對話界面
- 澄清問題、結構化答案卡、Trace tree 展示
- 答案評分、回饋面板
- 新問題建立 modal

**後端：**
- 身分與會話 API
- 使用者帳號與角色管理 API
- 檔案上傳、解析、索引 API
- 檢索服務與問題判定
- 結構化答案生成服務
- 澄清問題生成服務
- 回饋與 AI 自評 API
- 新問題建立與持久化 API

**資料與儲存：**
- 使用者、帳號、角色、權限 SQLite 模式
- 檔案、片段、Issue Trace 和 Problem Trace 結構
- ChromaDB 集合管理
- 本地檔案存儲與版本管理

---

## 3. 功能路線圖 — 5 個發行版本

### **V1: 基礎認證與存取控制** (G01 - Authentication & Access Management)

**目的：** 建立第一個功能版本基線。使用者必須能登入、登出，系統必須保護受限制功能，管理者必須能治理人員帳號、角色與存取權限。

**核心功能：**
- 使用者登入、登入失敗、登出與工作階段處理
- 未驗證使用者導向 `/login`；登入成功後進入主要功能
- 受保護前端路由與後端 API 授權檢查
- 人員帳號檢視、建立、啟用、停用、鎖定與解鎖
- 角色與權限模型（至少區分一般使用者與管理人員）
- 登入嘗試、帳號狀態與重要權限異動的稽核

**UI 設計參考：** 
- Login 頁面：電子郵件、密碼輸入；提交中、失敗、成功狀態
- User Management 頁面：帳號列表、狀態管理、角色分配

**成功標準：**
- ✅ 使用者可依設計完成登入、看到提交中與失敗狀態、成功後進入主要功能
- ✅ 登出清除工作階段並導向 `/login`
- ✅ 未驗證或權限不足的要求在前端路由與後端 API 得到一致、安全的處理
- ✅ 管理人員可檢視與管理帳號狀態
- ✅ 登入失敗、帳號狀態與重要權限變更具有可驗證的稽核記錄

---

### **V2: 個人化介面設定** (G02 - Personal Interface Settings)

**目的：** 已登入使用者可調整並保存個人顯示資料、介面語言與外觀主題，在不同工作階段獲得一致的使用體驗。

**核心功能：**
- 個人設定頁與目前使用者資料載入
- 顯示名稱編輯與儲存
- 個人頭像上傳、替換與移除
- 介面語言選擇（`zh-Hant`、`en`）與偏好持久化
- 外觀主題選擇（Light、Dark、System）與全站套用
- 主題即時預覽與系統主題變更監聽
- 未儲存變更、儲存中、成功、失敗與取消流程

**UI 設計參考：**
- Personal Settings 頁面：使用者資料、語言選擇、主題開關、頭像上傳區域

**成功標準：**
- ✅ 已登入使用者可開啟個人設定頁並看到目前的個人資料與偏好
- ✅ 使用者可修改顯示名稱及符合限制的頭像，得到成功或失敗回饋
- ✅ 使用者可切換語言，介面語言依偏好更新
- ✅ 使用者可切換主題，整個應用程式依設計 token 正確更新
- ✅ 個人設定跨工作階段保留，不會修改其他使用者資料

---

### **V3: 檔案上傳與列表** (G03 - File Upload & List)

**目的：** 使用者可上傳支援文件、看到處理進度，在檔案列表中瀏覽文件、處理狀態與已解析欄位，使文件成為後續問答與知識回饋的可追溯證據來源。

**核心功能：**
- 檔案選擇、拖放與上傳
- 上傳佇列與上傳進度顯示
- 上傳後的解析、索引與就緒狀態（`Upload → Parsing → Indexing → Ready`）
- 檔案持久化與檔案元資料持久化
- 支援格式的文字擷取與索引準備
- 上傳文件自動分解為 Issue Trace 或 Problem Trace 片段
- 檔案列表、基本元資料、處理狀態與已解析欄位顯示

**UI 設計參考：**
- File Upload 頁面：拖放區、檔案選擇、上傳進度卡
- File List 頁面：檔案表格，列出名稱、大小、上傳時間、狀態、欄位標籤

**成功標準：**
- ✅ 使用者可透過設計指定的流程選擇、拖放並上傳文件
- ✅ 上傳佇列能顯示每個文件的進度、目前階段、錯誤與完成狀態
- ✅ 上傳文件經過解析、索引並進入 Ready 狀態
- ✅ 檔案與元資料被持久化；產生可追溯的 Issue Trace / Problem Trace 片段
- ✅ 使用者可在 File List 中瀏覽文件、處理狀態與已解析欄位

---

### **V4: 問答對話** (G04 - Issue Trace Conversation)

**目的：** 使用者可在 Issue Trace Search 中提出支援問題，系統能在必要時澄清，並回傳具有結構化欄位、證據引用與可追溯來源的答案。

**核心功能：**
- 使用者問題輸入與對話式互動
- 查詢不足時的澄清問題
- 前端維護對話上下文；後端預設保持無狀態
- 根據已上傳、已解析、已索引的文件進行檢索
- 檢索前問題判定
- 結構化 Issue Trace Answer（固定欄位分類）
- 來源引用、證據、信心與相似度顯示
- 低信心與無結果狀態
- Trace tree 的展開與收合

**UI 設計參考：**
- Issue Trace Search 頁面：問題輸入框、澄清問題卡、結構化答案卡、Trace tree
- 答案狀態：`clarifying`、`answering`、`lowConfidence`、`no_results`

**成功標準：**
- ✅ 使用者可輸入支援問題並送出
- ✅ 不完整的問題會觸發有針對性的澄清問題
- ✅ 系統可根據已上傳文件回傳結構化 Issue Trace Answer
- ✅ 答案包含固定欄位、Trace tree、來源引用、證據、信心資訊
- ✅ 低信心與無結果狀態依設計呈現
- ✅ 後端對對話歷史保持無狀態

---

### **V5: 知識回饋** (G05 - Knowledge Feedback)

**目的：** 使用者可對答案品質提供回饋，系統可產生 AI 自我評估，並可將弱答案或未解案例轉換為保留 Problem Trace 上下文與證據連結的結構化問題。

**核心功能：**
- 答案評分面板（評分、快速標籤、評論）
- 使用者提交回饋後觸發 AI 自我評估
- AI 自評結果顯示（總分與多個品質維度）
- 回饋記錄持久化並連結到相關答案上下文
- 從目前答案建立結構化問題
- 建立的問題保留來源查詢、答案、Problem Trace 欄位與連結證據
- 問題建立後確認與可追溯連結

**UI 設計參考：**
- Rating Panel：評分按鈕、快速標籤、評論文本框、提交按鈕
- AI Self-Assessment 卡：總分、相關性、準確性、完整性、可追溯性、可操作性
- New Issue Modal：問題建立表單、Problem Trace 欄位、證據連結確認

**成功標準：**
- ✅ 使用者可在支援的答案上看到答案評分面板
- ✅ 使用者可提交評分、快速標籤與評論
- ✅ 未選擇評分前不能提交回饋
- ✅ 使用者提交回饋後會觸發 AI 自我評估
- ✅ AI 自評結果包含總分與多個品質維度
- ✅ 回饋被持久化並連結到相關答案上下文
- ✅ 使用者可根據當前答案建立結構化問題，保留 Problem Trace 上下文與連結證據

---

## 4. 跨版本的共同設計原則

### 可追溯性

所有版本的設計都優先考慮證據可追溯性：
- **V3 (File Upload)：** 檔案作為證據來源，保留穩定的檔案與片段識別資料
- **V4 (Issue Trace Search)：** 答案的每個部分都保留證據可追溯性
- **V5 (Knowledge Feedback)：** 回饋與新問題建立都保留來源查詢、答案、Problem Trace 與連結證據

### 無狀態後端設計

除了必要的持久化資料（使用者、檔案、回饋）外：
- 後端對於使用者對話歷史記錄預設保持無狀態
- 前端負責維護對話上下文並隨請求送出
- 每個請求都包含足夠的上下文以獨立處理

### 權限强制

所有權限檢查都必須在後端 API 強制執行，不能只依賴前端隱藏控制項。

### UI 設計契約

所有 UI 都遵循 `docs/design/` 規格：
- 版面配置和狀態設計
- 互動流程和微動畫
- 響應式佈局和無障礙需求
- 設計 token（色彩、間距、排版）

---

## 5. 已確認的技術決策

### 保留堆疊決策

除非後來明確更改，否則以下決定應視為已確認：

| 決策                               | 狀態   | 理由                         |
| ---------------------------------- | ------ | ---------------------------- |
| 前端為 React SPA，不進行伺服器渲染 | ✅ 確認 | 客戶端支援、更好的互動性     |
| 後端為 FastAPI REST API            | ✅ 確認 | 現代化、型別安全、易於擴展   |
| ChromaDB 用於向量檢索              | ✅ 確認 | 本地優先、可擴展、易於整合   |
| SQLite 用於結構化資料              | ✅ 確認 | 開發便利、無需外部服務       |
| OpenAI API 作為預設 LLM 供應商     | ✅ 確認 | 功能完整、模型多樣           |
| 專案保持本地可執行                 | ✅ 確認 | 開發效率、降低初期部署複雜度 |

### 需要後續決策的項目

| 項目                               | 目前狀態 | 下游決策                 |
| ---------------------------------- | -------- | ------------------------ |
| JWT vs Opaque Token 格式           | ⏳ 未決   | V1 Authentication 實施時 |
| Email Service (SendGrid/SMTP/Mock) | ⏳ 未決   | V1 或需郵件通知時        |
| Session Storage (Database/Redis)   | ⏳ 未決   | 根據擴展性需求           |
| 審計日誌實施範圍 (MVP/v2)          | ⏳ 未決   | 合規需求確認時           |

---

## 6. 文件使用順序

開始或復原工作時，請依照下列順序讀取：

```text
1. README.md                                    # 公開專案說明
2. AGENTS.md                                    # 本機 AI 代理定義
3. CLAUDE.md                                    # 本機 Claude 工作流程
4. .adc/status.md                              # 目前開發狀態
5. .adc/memory.md                              # 跨會話知識
6. docs/formulation/goals/g00-product-goals-roadmap.md  # 本文件
7. docs/engineering/architecture.md             # 技術架構深度
8. docs/engineering/stack.md                    # 堆疊細節
9. 相關 Goal 或 Objective 文件                  # 按版本順序
10. 相關 UI 設計文件 (docs/design/u*.md)        # 正在實施的版本
```

---

## 7. 預期的支援文件集合

### 已提供的文件

| 類型           | 檔案                                                            | 狀態                   |
| -------------- | --------------------------------------------------------------- | ---------------------- |
| **Goal**       | docs/formulation/goals/g00-product-goals-roadmap.md             | ✅ 本文件               |
| **Intent**     | docs/formulation/intents/i02-saas-organization-onboarding.md    | ✅ 已有                 |
| **Objective**  | docs/formulation/objectives/o02-saas-organization-onboarding.md | ✅ 已有                 |
| **Spec**       | docs/specs/srs.md, sds.md, cas.md, cis.md, css.md, sts.md       | ✅ 已有                 |
| **Design**     | docs/design/u02-saas-organization-onboarding.md                 | ✅ 已有                 |
| **Tasks**      | docs/workflow/tasks/o02/t{01..15}-*.md                          | ✅ 已有 (15 tasks)      |
| **Boundaries** | docs/workflow/boundaries/o02-t{01..15}-*.md                     | ✅ 已有 (15 boundaries) |

### 待定的文件

| 類型         | 檔案                                  | 預計時間   |
| ------------ | ------------------------------------- | ---------- |
| V1 Intent (G01)    | docs/formulation/intents/i01-authentication-access-management.md    | 本週   |
| V1 Objective (G01) | docs/formulation/objectives/o01-authentication-access-management.md | 本週   |
| V2-V5 Goals        | docs/formulation/goals/g{02..05}-*.md                              | V1 完成後 |
| V2-V5 Intents      | docs/formulation/intents/i{02..05}-*.md                            | 按版本順序 |
| V2-V5 Objectives   | docs/formulation/objectives/o{02..05}-*.md                         | 按版本順序 |

---

## 8. UI 設計追蹤與缺失項目

### V1 (Authentication & Access Management) - UI 設計

**需要的 UI 頁面：**

| UI 頁面 | 檔案位置 | 設計工具 | 狀態 | 備註 |
|---------|---------|---------|------|------|
| Login 頁面 | docs/design/auth/login.html | Figma/HTML | ⏳ 進行中 | 登入表單、錯誤狀態、載入中狀態 |
| User Management 頁面 | docs/design/admin/user_management.html | Figma/HTML | ⏳ 進行中 | 帳號列表、狀態指示、角色編輯、刪除/停用操作 |
| 登出確認 Modal | docs/design/auth/logout_confirmation.html | Figma/HTML | ⏳ 待建立 | 登出前確認 modal |
| 帳號鎖定提示 | docs/design/auth/account_locked.html | Figma/HTML | ⏳ 待建立 | 帳號被鎖定時的通知頁面 |
| 權限不足錯誤頁 | docs/design/auth/unauthorized.html | Figma/HTML | ⏳ 待建立 | 403 Forbidden 時的錯誤頁面 |

**待補項目：**
- ⚠️ 登出確認 modal 的交互設計
- ⚠️ 帳號鎖定狀態的視覺提示
- ⚠️ 角色權限矩陣的 UI 表示方法
- ⚠️ 密碼重設流程的 UI（如適用）

---

### V2 (Personal Interface Settings) - UI 設計

**需要的 UI 頁面：**

| UI 頁面 | 檔案位置 | 設計工具 | 狀態 | 備註 |
|---------|---------|---------|------|------|
| Personal Settings 頁面 | docs/design/settings/personal_settings.html | Figma/HTML | ⏳ 進行中 | 顯示名稱、頭像、語言、主題設定 |
| 頭像上傳區域 | docs/design/settings/avatar_upload.html | Figma/HTML | ⏳ 待建立 | 拖放 / 選擇上傳、預覽、移除 |
| 語言切換下拉菜單 | docs/design/settings/language_selector.html | Figma/HTML | ⏳ 待建立 | 語言選項、實時切換、保存狀態 |
| 主題切換面板 | docs/design/settings/theme_selector.html | Figma/HTML | ⏳ 待建立 | Light / Dark / System 選項、實時預覽 |
| 設定保存確認 Toast | docs/design/settings/save_confirmation.html | Figma/HTML | ⏳ 待建立 | 保存成功、失敗、載入中的提示 |

**待補項目：**
- ⚠️ 未儲存變更的警告機制
- ⚠️ 系統主題變更監聽的 UI 反饋
- ⚠️ 頭像上傳的檔案大小限制提示
- ⚠️ 語言切換時的過渡效果

---

### V3 (File Upload & List) - UI 設計

**需要的 UI 頁面：**

| UI 頁面 | 檔案位置 | 設計工具 | 狀態 | 備註 |
|---------|---------|---------|------|------|
| File Upload 頁面 | docs/design/files/file_upload.html | Figma/HTML | ⏳ 進行中 | 拖放區、檔案選擇、上傳佇列 |
| File List 頁面 | docs/design/files/file_list.html | Figma/HTML | ⏳ 進行中 | 檔案表格、狀態指示、處理進度 |
| 上傳進度卡 | docs/design/files/upload_progress_card.html | Figma/HTML | ⏳ 待建立 | 單個檔案的上傳進度、錯誤狀態 |
| 檔案元資料顯示 | docs/design/files/file_metadata_detail.html | Figma/HTML | ⏳ 待建立 | 檔案詳情、已解析欄位、時間戳 |
| 解析失敗 Modal | docs/design/files/parsing_error_modal.html | Figma/HTML | ⏳ 待建立 | 檔案解析失敗的錯誤提示和重試選項 |

**待補項目：**
- ⚠️ 大檔案上傳的進度分段展示
- ⚠️ 檔案類型不支援的錯誤提示
- ⚠️ 已解析欄位的可視化標籤系統
- ⚠️ 檔案刪除確認流程

---

### V4 (Issue Trace Conversation) - UI 設計

**需要的 UI 頁面：**

| UI 頁面 | 檔案位置 | 設計工具 | 狀態 | 備註 |
|---------|---------|---------|------|------|
| Issue Trace Search 頁面 | docs/design/search/issue_trace_search.html | Figma/HTML | ⏳ 進行中 | 問題輸入、對話歷史、答案卡 |
| 澄清問題卡 | docs/design/search/clarifying_question_card.html | Figma/HTML | ⏳ 待建立 | 澄清問題呈現、快速回答選項 |
| 結構化答案卡 | docs/design/search/structured_answer_card.html | Figma/HTML | ⏳ 待建立 | Issue Trace 欄位、Trace tree、引用 |
| Trace Tree 展示 | docs/design/search/trace_tree_view.html | Figma/HTML | ⏳ 待建立 | 樹形結構、展開/收合、欄位標籤 |
| 無結果提示 | docs/design/search/no_results_state.html | Figma/HTML | ⏳ 待建立 | 無匹配答案時的提示和替代行動 |
| 低信心警告 | docs/design/search/low_confidence_warning.html | Figma/HTML | ⏳ 待建立 | 答案信心度指示、警告提示 |

**待補項目：**
- ⚠️ 澄清問題的分支邏輯 UI 表示
- ⚠️ 證據引用的點擊展開效果
- ⚠️ 對話歷史的滾動和載入舊訊息
- ⚠️ 答案信心度視覺化（百分比/顏色）
- ⚠️ 相似度指示的 UI 設計

---

### V5 (Knowledge Feedback) - UI 設計

**需要的 UI 頁面：**

| UI 頁面 | 檔案位置 | 設計工具 | 狀態 | 備註 |
|---------|---------|---------|------|------|
| 答案評分面板 | docs/design/feedback/rating_panel.html | Figma/HTML | ⏳ 待建立 | 評分按鈕、快速標籤、評論文本框 |
| AI 自評結果卡 | docs/design/feedback/ai_self_assessment_card.html | Figma/HTML | ⏳ 待建立 | 總分、多個品質維度顯示 |
| 新問題建立 Modal | docs/design/feedback/new_issue_modal.html | Figma/HTML | ⏳ 待建立 | 問題表單、Problem Trace 欄位、提交 |
| 問題建立成功確認 | docs/design/feedback/issue_created_confirmation.html | Figma/HTML | ⏳ 待建立 | 建立成功提示、問題連結、導航 |
| 回饋歷史檢視 | docs/design/feedback/feedback_history_view.html | Figma/HTML | ⏳ 待建立 | 使用者提交的回饋記錄、篩選、搜尋 |

**待補項目：**
- ⚠️ 評分按鈕的視覺設計（星號/數字/emoji）
- ⚠️ 快速標籤的預設選項和自訂方式
- ⚠️ AI 自評各維度的視覺化展示（進度條/圓形/分數）
- ⚠️ Problem Trace 欄位與原始答案欄位的映射 UI
- ⚠️ 回饋提交前的最終確認流程

---

### 設計資產共享清單

**跨版本通用 UI 元件：**

| 元件 | 需要的設計 | 狀態 | 位置 |
|-----|-----------|------|------|
| Button（各種大小和狀態） | Primary / Secondary / Tertiary | ⏳ 待建立 | docs/design/tokens/buttons.html |
| Input 欄位（文本、密碼、數字） | 正常 / 焦點 / 禁用 / 錯誤狀態 | ⏳ 待建立 | docs/design/tokens/inputs.html |
| Modal / Dialog | 標準尺寸、確認、警告 | ⏳ 待建立 | docs/design/tokens/modals.html |
| Toast / Notification | 成功 / 失敗 / 警告 / 資訊 | ⏳ 待建立 | docs/design/tokens/toasts.html |
| 表格（Table） | 排序 / 分頁 / 展開 | ⏳ 待建立 | docs/design/tokens/tables.html |
| 卡片（Card） | 基本 / 互動 / 狀態指示 | ⏳ 待建立 | docs/design/tokens/cards.html |
| 標籤（Badge / Tag） | 各種顏色和大小 | ⏳ 待建立 | docs/design/tokens/badges.html |
| 進度條（Progress Bar） | 線性 / 圓形 | ⏳ 待建立 | docs/design/tokens/progress.html |
| 載入中狀態（Skeleton / Spinner） | 各種形式 | ⏳ 待建立 | docs/design/tokens/loaders.html |

**設計系統 Token：**

- 色彩系統（Light / Dark 主題）
- 排版（字體、大小、行高、粗細）
- 間距（margin, padding 標準化）
- 圓角（border-radius 標準化）
- 陰影（深度和層級）
- 轉換和動畫（時間、緩動函數）

**需要補充的文件：**
- ⚠️ docs/design/design-system.md - 完整的設計系統文件
- ⚠️ docs/design/accessibility-guidelines.md - WCAG 2.1 AA 合規指南
- ⚠️ docs/design/responsive-breakpoints.md - 各裝置的響應式規則
- ⚠️ docs/design/interaction-patterns.md - 常見互動模式（展開/收合、拖放等）

---

### 設計回饋和待決項目

**設計評審清單（Checkpoint）：**

1. **色彩無障礙檢查**
   - 色盲友善的色彩對比檢查
   - 不仰賴色彩傳達資訊（配合圖標、文本）

2. **鍵盤導航與焦點管理**
   - 所有互動元素可透過 Tab 鍵訪問
   - 焦點指示器清晰可見

3. **螢幕閱讀器相容性**
   - ARIA label 和 role 完整
   - 表格標題和關聯正確

4. **動畫與過渡**
   - 提供 `prefers-reduced-motion` 支援
   - 所有動畫時間在 200-400ms 之間

5. **響應式驗證**
   - Mobile (< 768px)、Tablet (768-1023px)、Desktop (≥ 1024px)
   - 觸摸目標大小 ≥ 44x44px

6. **明確的錯誤和成功狀態**
   - 各狀態都有視覺區別和文字提示
   - 表單驗證錯誤清晰且可操作

---

## 10. 成功條件

本 goal 在以下情況下完成：

- ✅ 產品願景已明確定義
- ✅ 技術堆疊已確認並取得共識
- ✅ 5 個版本的功能目標已清楚描述
- ✅ 每個版本的核心功能、UI 設計參考與成功標準已定義
- ✅ 可追溯性、無狀態後端、權限强制等跨版本設計原則已確立
- ✅ 文件使用順序已明確，便於新貢獻者快速上手
- ✅ 後續 Objective、Task 和實施工作有清晰的依賴關係

---

## 11. 下游工作

| 工作項目                           | 優先級 | 預計開始      |
| ---------------------------------- | ------ | ------------- |
| V1 (G01) 詳細 Objective 與任務規劃 | 🔴 高   | 立即          |
| V1 (G01) UI 設計完成               | 🔴 高   | 立即          |
| V1 (G01) 實施與測試                | 🔴 高   | 規劃後 3-4 周 |
| V2-V5 Goal 詳細規劃                | 🟡 中   | V1 完成後     |
| 技術背景文件更新                   | 🟡 中   | 持續更新      |
| 審計日誌與合規需求評估             | 🟡 中   | V1 完成後     |

---

**文件建立日期：** 2026-08-14  
**最後更新：** 2026-08-14  
**維護者：** Software Issue Assistant Team
