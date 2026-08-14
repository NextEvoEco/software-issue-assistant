# Software Issue Assistant 路線圖

## 目的

此路線圖定義 Software Issue Assistant 的版本順序、範圍邊界與對應的 DevFlow 目標文件。

它用於任務分解、實作與驗證之前的高階對齊。細部需求、技術決策、任務拆分與執行證據應放在對應的 goal、objective、task、context 或 evidence 文件中。

---
## 專案定位

Software Issue Assistant 是技術支援工程師的以問題為中心的支援助手。

其核心方向為：

- 將問題視為一流實體
- 將文件視為證據來源
- 保留診斷推理，而不僅僅是最終答案
- 每個答案都要求可追溯性和引用

重建應保留從身分與介面基線，到文件蒐集、問答檢索與知識回饋的遞進關係。

---
## 版本總結

| 版本 | 名稱               | 目標                                                   | 主要參考                            |
| ---- | ------------------ | ------------------------------------------------------ | ----------------------------------- |
| v0   | 初始化             | 準備用於重建的儲存庫、堆疊和工作文件                   | `g0`                                |
| v1   | 登入及人員權限管理 | 建立登入、人員管理、角色與存取權限治理基線             | `g5`、Login、User Management        |
| v2   | 個人化介面設定     | 建立已登入使用者的個人資料、語言與外觀偏好             | `g6`、Personal Settings             |
| v3   | 檔案上傳與列表     | 完成檔案上傳、處理狀態與檔案列表工作流程               | `g1` ~ `g4`、File Upload、File List |
| v4   | 問答對話           | 完成 Issue Trace Search 問答對話與引用呈現，不包含回饋 | `g1` ~ `g3`、Issue Trace Search     |
| v5   | 知識回饋           | 完成答案評分、AI 自評與結構化問題建立                  | `g4`                                |

---
## v0 - 初始化

### 目標

在編寫應用程式程式碼之前建立乾淨的重建基線。

### 核心能力

- 確認技術棧
- 確認儲存庫工作模型
- 辨識哪些 DevFlow 檔案具有權威性
- 定義重建路線圖
- 準備後續規劃文件

### 主要參考

- `.devflow/goal/g0-technical-stack.md`
- `.devflow/goal/roadmap.md`
- `README.md`

### 完成訊號

重建團隊可以解釋預期的版本順序、已確認的堆疊與後續任務規劃基線。

---
## v1 - 登入及人員權限管理

### 目標

對應 `g5-authentication-access-management`，建立安全且可追溯的登入、人員帳號、角色與存取權限管理基線。

### 核心能力

- 使用者登入、登入失敗、工作階段與登出
- 受保護頁面與 API 的授權檢查
- 人員帳號啟用、停用、鎖定與解鎖
- 管理者的人員、角色與權限指派流程
- 登入嘗試、帳號狀態與重要權限異動稽核

### UI 設計參考

- `.devflow/design/README.md`
- `.devflow/design/Login.html`
- `.devflow/design/User Management.html`

### 邊界

- 不包含個人語言、主題與介面偏好；這些屬於 v2
- 不預設公開註冊、SSO 或第三方登入方案
- 權限必須由後端 API 強制執行，不能只依賴前端隱藏控制項

### 完成訊號

系統能安全完成登入與登出、保護頁面和 API，並依已確認的角色與權限規則管理人員存取。

---
## v2 - 個人化介面設定

### 目標

對應 `g6-personal-interface-settings`，讓已登入使用者調整並保存個人顯示資料、介面語言與外觀主題。

### 核心能力

- 個人設定頁與目前使用者資料載入
- 顯示名稱與頭像管理
- `zh-Hant` 與 `en` 介面語言
- Light、Dark 與 System 主題
- 主題即時預覽、全站套用與系統主題變更監聽
- 個人偏好儲存與跨工作階段載入
- Save、Cancel 與未儲存變更處理

### UI 設計參考

- `.devflow/design/README.md`
- `.devflow/design/Personal Settings.html`

### 邊界

- 不包含登入、登出、帳號狀態、角色或權限管理；這些屬於 v1
- 不提供任意自訂版面或使用者建立主題
- 語言偏好不會翻譯文件內容

### 完成訊號

個人設定能安全儲存並在後續工作階段恢復，且所有相關畫面與狀態符合 `.devflow/design/`。

---
## v3 - 檔案上傳與列表

### 目標

參考 `g1-basic-rag` 到 `g4-knowledge-feedback` 中與文件蒐集、解析、索引、欄位分析和可追溯性相關的需求，完成檔案上傳與檔案列表工作流程。

### 核心能力

- 檔案選擇、拖放與上傳
- 上傳佇列與進度顯示
- 解析、索引與就緒狀態
- 檔案持久化與檔案元資料持久化
- 檔案列表、檔案狀態與已解析欄位顯示
- 上傳文件作為後續問答與知識回饋的證據來源

### UI 設計參考

- `.devflow/design/README.md`
- `.devflow/design/File Upload.html`
- `.devflow/design/File List.html`

### 參考目標

- `g1-basic-rag`：文件上傳、檔案列表、索引與引用基線
- `g2-issue-trace-rag`：Issue Trace 片段擷取與問題導向資料模型
- `g3-problem-trace-acquisition`：自動文件分解、處理狀態與共享片段模型
- `g4-knowledge-feedback`：後續回饋與問題建立所需的答案、證據與來源連結需求

### 邊界

- 不包含主要問答對話流程；這些屬於 v4
- 不包含答案評分、AI 自評或 New Issue 建立；這些屬於 v5
- 不在 File List 畫面觸發重新分析；解析應發生在上傳管線

### 完成訊號

使用者可以上傳文件、看到處理進度、在列表中瀏覽文件與解析狀態，且文件資料能作為後續 Issue Trace Search 的可追溯證據來源。

---
## v4 - 問答對話

### 目標

參考 `g1-basic-rag` 到 `g3-problem-trace-acquisition`，完成 Issue Trace Search 問答對話、澄清、檢索、結構化答案與引用呈現。

此版本明確不包含知識回饋能力。

### 核心能力

- 使用者問題輸入與對話式互動
- 查詢不足時的澄清問題
- 根據已上傳與已解析文件進行檢索
- 結構化 Issue Trace Answer
- 來源引用、證據、信心與相似度顯示
- 低信心與無結果狀態
- Trace tree 展開與收合

### UI 設計參考

- `.devflow/design/README.md`
- `.devflow/design/Issue Trace Search.html`

### 參考目標

- `g1-basic-rag`：搜尋、回答與來源引用基線
- `g2-issue-trace-rag`：檢索前問題判定、Issue Trace 答案結構與欄位分類
- `g3-problem-trace-acquisition`：互動式澄清、跨文件欄位聚合與諮詢 UI 狀態

### 邊界

- 不包含答案評分面板
- 不包含 AI 自我評估
- 不包含 New Issue 建立
- 不包含回饋持久化或檢索權重調整

### 完成訊號

使用者可以在 Issue Trace Search 中提出問題，系統能在必要時澄清，並回傳具有結構化欄位、證據引用與可追溯來源的答案。

---
## v5 - 知識回饋

### 目標

參考 `g4-knowledge-feedback`，完成答案品質回饋、AI 自我評估與從弱答案建立結構化問題的工作流程。

### 核心能力

- 答案評分面板
- 使用者評分、標籤與評論提交
- 使用者提交回饋後觸發 AI 自我評估
- 回饋記錄持久化
- 從答案建立結構化問題
- 問題建立後確認與可追溯連結

### UI 設計參考

- `.devflow/design/README.md`
- `.devflow/design/Issue Trace Search.html`

### 參考目標

- `g4-knowledge-feedback`

### 邊界

- 不在此版本重新定義 v4 的主要問答流程
- 不包含自適應學習或根據回饋自動調整權重
- 不加入企業審批流程

### 完成訊號

使用者可以對答案進行評分、提交回饋、查看 AI 自我評估，並根據同一答案建立保留 Problem Trace 上下文與證據連結的結構化問題。

---
## 重建優先權

重建應遵循以下順序：

1. 確認堆疊和儲存庫文件。
2. 完成 v1 登入及人員權限管理。
3. 完成 v2 個人化介面設定。
4. 完成 v3 檔案上傳與列表。
5. 完成 v4 問答對話，但不包含回饋。
6. 完成 v5 知識回饋。

不得在缺少較低版本基礎之前實作更高版本，除非目前 objective 或 task 明確核准偏離。

---
## 所需的支援文件

預計以下文件將指導重建：

- `.devflow/goal/roadmap.md`
- `.devflow/goal/g0-technical-stack.md`
- `.devflow/goal/g1-basic-rag.md`
- `.devflow/goal/g2-issue-trace-rag.md`
- `.devflow/goal/g3-problem-trace-acquisition.md`
- `.devflow/goal/g4-knowledge-feedback.md`
- `.devflow/goal/g5-authentication-access-management.md`
- `.devflow/goal/g6-personal-interface-settings.md`
- `.devflow/objective/o1-basic-rag.md`
- `.devflow/objective/o2-problem-trace-rag.md`
- `.devflow/objective/o3-problem-trace-acquisition.md`
- `.devflow/objective/o4-knowledge-feedback.md`
- `.devflow/objective/o5-authentication-access-management.md`
- `.devflow/objective/o6-personal-interface-settings.md`
- `.devflow/tasks/o1/*`
- `.devflow/tasks/o2/*`
- `.devflow/tasks/o3/*`
- `.devflow/tasks/o4/*`
- `.devflow/tasks/o5/*`
- `.devflow/tasks/o6/*`
- `.devflow/design/README.md`
- `.devflow/design/Login.html`
- `.devflow/design/User Management.html`
- `.devflow/design/Personal Settings.html`
- `.devflow/design/File Upload.html`
- `.devflow/design/File List.html`
- `.devflow/design/Issue Trace Search.html`
- `README.md`

當實現細節發生衝突時，優先選擇最具體的版本目標、設計文件或任務文件，而不是一般摘要。

---
## 路線圖使用規則

使用此文件用於：

- 版本排序
- 範圍框架
- 重建對齊方式
- 里程碑式的溝通

請勿將此文件用於：

- 低階實作步驟
- 臨時調試筆記
- 任務執行日誌
- 測試證據

這些屬於目標、任務、證據或上下文文件。
