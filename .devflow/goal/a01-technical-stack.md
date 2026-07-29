# 目標 G01：技術堆疊基線

## 目的

本文件確認了重建開始前所需的技術堆疊和最低支援文件。

它是架構決策、任務規劃和未來實作工作的基線參考。

---
## 目標

為重建專案定義已確認的堆疊，並確定哪些檔案應用作規劃和重建參考。

在重新建立任何原始程式碼之前，本文件應減少歧義。

---
## 已確認的應用方向

### 產品名稱

`Software Issue Assistant`

### 產品類型

AI輔助軟體支援諮詢系統

### 主要使用者

- 現場應用工程師（FAE）
- 客戶技術支援（CTS）
- 技術支援工程師
- 解決方案工程師
- 產品支援工程師
- 客戶成功工程師

### 核心產品方向

- 以問題為中心的檢索
- 有證據支持的答案
- 診斷推理保存
- 預設引用和可追溯性

---
## 確認的技術堆疊

### 前端

- React
- 打字稿
- SPA架構

### 後端

- Python 3.12
- FastAPI
- REST API架構

### 向量檢索

- ChromaDB

### 結構化儲存

- SQLite

### 人工智慧與嵌入

- OpenAI API

### 開發模式

- 本地優先發展
- 從 DevFlow 工件重建儲存庫
- `.devflow/`、`AGENTS.md` 和 `CLAUDE.md` 可能只存在於本機開發分支中

---
## 保留堆疊決策

除非後來明確更改，否則以下決定應視為已確認：

- 前端仍然是 React SPA，而不是伺服器渲染的前端
- 後端仍然是基於 FastAPI 的 REST API
- 向量檢索在重建基線中使用 ChromaDB
- 結構化應用程式資料在重建基線中使用 SQLite
- OpenAI API是預設的LLM和嵌入供應商
- 在引入任何生產部署問題之前，專案應保持本地可執行

---
## 預期的主要程式碼區域

預計重建至少將引入以下程式碼區域：

### 前端

- 應用程式外殼
- 上傳頁面或上傳面板
- 文件列表頁面
- 搜尋和諮詢頁面
- 引文和證據顯示組件

### 後端

- API入口點
- 上傳API
- 檔案清單API
- 索引管道
- 檢索服務
- 答案生成服務
- 後續版本的回饋與發布API

### 資料與儲存

- 文件、片段、回饋和問題記錄的 SQLite 模式
- ChromaDB收藏管理
- 上傳文件的本機文件存儲

---
## 所需的支援文件

在實作開始之前，應提供並審查以下文件：

### 核心公開專案文件

- `README.md`
- `LICENSE`

### 本機工作流程文件

- `AGENTS.md`
- `CLAUDE.md`
- `.devflow/status.md`
- `.devflow/memory.md`

### Goal 與 Objective 文件

- `.devflow/goal/roadmap.md`
- `.devflow/goal/g00-technical-stack.md`
- `.devflow/objective/o0-init.md`
- `.devflow/objective/o1-basic-rag.md`
- `.devflow/objective/o2-problem-trace-rag.md`
- `.devflow/objective/o3-problem-trace-acquisition.md`
- `.devflow/objective/o4-knowledge-feedback.md`

### 任務文件

- `.devflow/tasks/o0/t01-project-setup.md`
- `.devflow/tasks/o1/*`
- `.devflow/tasks/o2/*`
- `.devflow/tasks/o3/*`
- `.devflow/tasks/o4/*`

### 上下文文件

- `.devflow/context/architecture.md`
- `.devflow/context/stack.md`
- `.devflow/context/dependencies.md`
- `.devflow/context/conventions.md`
- `.devflow/context/repo-structure.md`

---
## 文件使用順序

開始或復原重建工作時，請依照下列順序使用這些檔案：

1. `README.md`
2. `AGENTS.md`
3. `CLAUDE.md`
4. `.devflow/goal/roadmap.md`
5. `.devflow/goal/g00-technical-stack.md`
6. `.devflow/status.md`
7. `.devflow/memory.md`
8. 目前目標文件
9. 當前任務文件
10. 根據需要提供相關背景和證據文件

如果當前分支中缺少本地文件，請繼續處理剩餘的追蹤或可用文件，並在必要時記錄間隙。

---
## 重建規則

在編寫程式碼之前：

- 確認相關版本目標
- 確認作品是否屬於v1、v2、v3或v4
- 避免過早實現更高版本的功能
- 喜歡簡單的、本地可執行的架構而不是推測抽象
- 在資料設計和 UI設計中保留證據可追溯性

---
## 初始後續文件維護

隨著重建的進展，請及時更新這些文件：

- `.devflow/status.md`
- `.devflow/memory.md`
- 澄清後的版本目標
- 分解變化時的任務文件
- 實作或驗證後的證據文件
- 新確認的架構細節出現時的上下文文件

---
## 成功條件

當滿足以下條件時，該目標就完成了：

- 堆疊已明確確認
- 最小工作文件集已知
- 重建任務可以參考一個共享的技術基線
- 未來的貢獻者無需猜測核心架構即可開始工作
