# 系統架構設計

**最後更新**：2026-07-29  
**版本**：0.1.0

---

## 架構概述

Software Issue Assistant 是一個 AI 輔助的軟體支援諮詢系統，採用前後端分離的 SPA（單頁應用）架構。系統支持多知識庫和多 LLM 提供者。

### 系統組成

前端層（React SPA）
  ├─ 文檔上傳與管理
  ├─ 知識庫選擇與切換
  ├─ 搜索與提問
  └─ 回答顯示與引用
        ↓ REST API
後端層（FastAPI）
  ├─ 知識庫管理
  ├─ 文檔上傳與處理
  ├─ 檢索與答案生成
  └─ 反饋與分析
        ↓
存儲層
  ├─ SQLite（結構化數據）
  ├─ ChromaDB（向量存儲）
  └─ 本地文件系統（文檔存儲）

---

## 模組設計

### 前端模組 (src/frontend/)

職責：
- 用戶界面與交互
- HTTP 客戶端與 API 調用
- 本地狀態管理
- 回答呈現與证據展示

主要頁面：
- Home — 首頁與導航
- Upload — 文檔上傳
- Documents — 知識庫文檔管理
- Search — 提問與回答

主要組件：
- KnowledgeBaseSelector — 知識庫選擇器
- DocumentUploader — 文檔上傳表單
- SearchBar — 搜索欄
- AnswerDisplay — 回答顯示
- EvidencePanel — 証據面板

### 後端模組 (src/backend/)

#### API 層
位置：app/api/v1/

端點結構：
- endpoints/health.py — 健康檢查
- endpoints/knowledge_bases.py — 知識庫管理
- endpoints/documents.py — 文檔操作
- endpoints/search.py — 搜索與檢索
- endpoints/answers.py — 回答生成

#### 服務層
位置：app/services/

服務模組：
- llm/ — LLM 提供者
  ├─ base.py — 抽象基類
  ├─ openai_provider.py — OpenAI 實現
  ├─ anthropic_provider.py — Anthropic 實現
  └─ provider_factory.py — 提供者工廠

- embedding/ — 嵌入提供者
  ├─ base.py — 抽象基類
  ├─ openai_embedding.py — OpenAI 嵌入
  └─ embedding_factory.py — 工廠

- 業務服務
  ├─ knowledge_base_service.py — 知識庫管理
  ├─ document_service.py — 文檔管理
  ├─ chunk_service.py — 文本分塊
  ├─ retrieval_service.py — 檢索服務
  └─ answer_service.py — 回答生成

#### 數據層
位置：app/models/, app/db/

- models/database.py — SQLAlchemy 表定義
- models/schemas.py — Pydantic 數據模型
- db/session.py — 數據庫會話
- db/init_db.py — 初始化腳本

#### 核心模組
位置：app/

- config.py — 環境配置
- main.py — FastAPI 應用入口
- core/security.py — 安全工具
- core/errors.py — 自定義異常
- core/logging.py — 日誌配置

---

## 數據流

### 上傳與索引流程

用戶上傳文檔
  ↓
API 端點接收驗證
  ↓
文檔 Service 保存文件
  ↓
文本提取 → 分塊 → 生成嵌入
  ↓
嵌入存儲到 ChromaDB
  ↓
元數據存儲到 SQLite
  ↓
返回成功響應

### 搜索與回答流程

用戶輸入問題
  ↓
前端發送搜索請求
  ↓
執行搜索
  ├─ 生成問題嵌入
  ├─ 在 ChromaDB 中檢索相似片段
  └─ 按相關性排序結果
  ↓
LLM Service 調用選定提供者
  ├─ 準備上下文（檢索結果）
  ├─ 構造提示詞
  └─ 調用 LLM API
  ↓
格式化回答與引用
  ↓
返回到前端展示

---

## 知識庫隔離

KnowledgeBase_A
├── 文檔集合（Doc_A1, Doc_A2, ...）
├── ChromaDB Collection (kb_a)
└── SQLite 記錄 (kb_id=1)

KnowledgeBase_B
├── 文檔集合（Doc_B1, ...）
├── ChromaDB Collection (kb_b)
└── SQLite 記錄 (kb_id=2)

隔離機制：
- API 中指定 knowledge_base_id 參數
- 搜索時只在指定知識庫的 ChromaDB Collection 執行
- SQLite 查詢基於 knowledge_base_id 過濾

---

## LLM 提供者支持

### 提供者抽象層

class LLMProvider(ABC):
  async def generate(question, context, **kwargs) -> str

class EmbeddingProvider(ABC):
  async def embed(text) -> List[float]

### 支持的提供者

第一階段（當前）：
- OpenAI（GPT-4, GPT-3.5-turbo）
- Anthropic（Claude）

第二階段（未來）：
- Ollama（本地開源模型）
- 其他 API 提供者

配置：
LLM_PROVIDER=openai  # 或 anthropic
LLM_MODEL=gpt-4
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...

---

## 安全與隱私

- API 金鑰：使用環境變數，不提交版本控制
- 數據隔離：不同知識庫物理隔離
- 本地存儲：不上傳外部服務
- 日誌安全：不記錄敏感信息
