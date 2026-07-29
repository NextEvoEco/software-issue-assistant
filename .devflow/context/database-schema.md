# 數據庫設計

**最後更新**：2026-07-29  
**版本**：0.1.0

---

## 存儲層概述

系統使用三層存儲：
1. SQLite — 結構化數據（元數據、記錄）
2. ChromaDB — 向量數據（嵌入、相似度檢索）
3. 文件系統 — 文檔文件（上傳的原始文件）

---

## SQLite 數據庫設計

### 表結構

#### knowledge_bases — 知識庫表
```sql
CREATE TABLE knowledge_bases (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    description TEXT,
    organization_id TEXT,
    project_id TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_org_id (organization_id),
    INDEX idx_proj_id (project_id)
);
```

職責：
- 存儲知識庫基本信息
- 支持按組織或項目分組

#### documents — 文檔表
```sql
CREATE TABLE documents (
    id TEXT PRIMARY KEY,
    knowledge_base_id TEXT NOT NULL,
    name TEXT NOT NULL,
    file_name TEXT NOT NULL,
    file_type TEXT,
    file_size INTEGER,
    file_path TEXT NOT NULL,
    upload_status TEXT DEFAULT 'pending',
    processing_status TEXT DEFAULT 'pending',
    total_chunks INTEGER,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (knowledge_base_id) REFERENCES knowledge_bases(id),
    INDEX idx_kb_id (knowledge_base_id),
    INDEX idx_status (upload_status, processing_status)
);
```

職責：
- 記錄上傳的文檔元數據
- 追蹤處理進度

#### document_chunks — 文檔片段表
```sql
CREATE TABLE document_chunks (
    id TEXT PRIMARY KEY,
    document_id TEXT NOT NULL,
    chunk_index INTEGER NOT NULL,
    content TEXT NOT NULL,
    token_count INTEGER,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (document_id) REFERENCES documents(id),
    INDEX idx_doc_id (document_id),
    UNIQUE(document_id, chunk_index)
);
```

職責：
- 存儲文檔分塊內容
- 支持快速查詢

#### embeddings — 嵌入向量表
```sql
CREATE TABLE embeddings (
    id TEXT PRIMARY KEY,
    chunk_id TEXT NOT NULL,
    model TEXT NOT NULL,
    vector_dimension INTEGER,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (chunk_id) REFERENCES document_chunks(id),
    INDEX idx_chunk_id (chunk_id),
    INDEX idx_model (model)
);
```

職責：
- 記錄嵌入元數據（不存儲向量本身，存儲在 ChromaDB）
- 追蹤用於嵌入的模型

#### answers — 回答表
```sql
CREATE TABLE answers (
    id TEXT PRIMARY KEY,
    knowledge_base_id TEXT NOT NULL,
    question TEXT NOT NULL,
    answer_text TEXT NOT NULL,
    model_used TEXT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (knowledge_base_id) REFERENCES knowledge_bases(id),
    INDEX idx_kb_id (knowledge_base_id),
    INDEX idx_created_at (created_at)
);
```

職責：
- 存儲生成的回答
- 支持歷史查詢

#### answer_references — 回答引用表
```sql
CREATE TABLE answer_references (
    id TEXT PRIMARY KEY,
    answer_id TEXT NOT NULL,
    chunk_id TEXT NOT NULL,
    relevance_score REAL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (answer_id) REFERENCES answers(id),
    FOREIGN KEY (chunk_id) REFERENCES document_chunks(id),
    INDEX idx_answer_id (answer_id),
    INDEX idx_chunk_id (chunk_id)
);
```

職責：
- 記錄回答引用的文檔片段
- 追蹤相關性評分

#### answer_feedback — 回答反饋表（O4）
```sql
CREATE TABLE answer_feedback (
    id TEXT PRIMARY KEY,
    answer_id TEXT NOT NULL,
    rating INTEGER CHECK(rating >= 1 AND rating <= 5),
    comment TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (answer_id) REFERENCES answers(id),
    INDEX idx_answer_id (answer_id),
    INDEX idx_rating (rating)
);
```

職責：
- 存儲用戶對回答的評分和評論

---

## ChromaDB 向量存儲設計

### Collection 結構

每個知識庫對應一個 ChromaDB Collection

Collection 名稱：kb_{knowledge_base_id}

文檔結構：
```json
{
    "ids": ["chunk_001", "chunk_002", ...],
    "embeddings": [[0.1, 0.2, ...], [0.3, 0.4, ...], ...],
    "metadatas": [
        {
            "document_id": "doc_001",
            "chunk_index": 0,
            "document_name": "example.pdf"
        },
        ...
    ],
    "documents": [
        "文檔片段內容 1",
        "文檔片段內容 2",
        ...
    ]
}
```

職責：
- 存儲嵌入向量
- 支持向量相似度搜索
- 關聯到文檔片段

---

## 文件系統存儲

### 目錄結構

uploads/
├── kb_{knowledge_base_id}/
│   ├── doc_{document_id}_original.pdf
│   ├── doc_{document_id}_original.txt
│   └── ...

職責：
- 存儲上傳的原始文件
- 支持文件恢復和審計

---

## 數據流與一致性

### 上傳與索引流程

1. 用戶上傳文件
   ↓
2. 存儲到 uploads/ → 創建 documents 記錄 (status=pending)
   ↓
3. 提取文本 → 分塊 → 創建 document_chunks 記錄
   ↓
4. 生成嵌入 → 存儲到 ChromaDB → 創建 embeddings 記錄
   ↓
5. 更新 documents.processing_status = completed

### 搜索流程

1. 用戶輸入問題
   ↓
2. 生成問題嵌入
   ↓
3. 在 ChromaDB 中搜索相似向量（按 kb_id Collection）
   ↓
4. 返回相關的 chunk_id
   ↓
5. 從 document_chunks 查詢內容
   ↓
6. 構建上下文，調用 LLM

### 一致性維護

- 刪除文檔時：刪除 documents 記錄 → 刪除 document_chunks → 刪除 ChromaDB 中的向量
- 嵌入模型更新時：重新計算所有嵌入

---

## 查詢示例

### 獲取知識庫的所有文檔
```sql
SELECT * FROM documents WHERE knowledge_base_id = ?
```

### 獲取文檔的所有片段
```sql
SELECT * FROM document_chunks WHERE document_id = ? ORDER BY chunk_index
```

### 獲取回答的所有引用
```sql
SELECT dc.content, ar.relevance_score 
FROM answer_references ar
JOIN document_chunks dc ON ar.chunk_id = dc.id
WHERE ar.answer_id = ?
ORDER BY ar.relevance_score DESC
```

### 查詢最近的回答
```sql
SELECT * FROM answers 
WHERE knowledge_base_id = ? 
ORDER BY created_at DESC 
LIMIT 10
```

---

## 數據庫初始化腳本

app/db/init_db.py 應包含：

1. 連接字符串配置
2. SQLAlchemy 引擎創建
3. 所有表的 create_all() 調用
4. ChromaDB 客戶端初始化
5. 默認知識庫創建（可選）

---

## 備份與恢復

SQLite 數據庫文件：app.db（位於項目根目錄或配置的位置）
- 完整備份：複製 .db 文件
- 增量備份：WAL（Write-Ahead Logging）模式

文件備份：整個 uploads/ 目錄

ChromaDB 備份：Chroma persist directory 中的所有數據

---

## 性能考慮

索引：
- knowledge_base_id 在 documents 中
- document_id 在 document_chunks 中
- chunk_id 在 answer_references 中

批量插入：
- 使用 bulk_insert 而不是逐條插入
- ChromaDB add() 支持批量操作

查詢優化：
- 使用 LIMIT 限制結果
- 使用 INDEX 加速過濾

---

## 擴展考慮（未來升級路徑）

SQLite → PostgreSQL
- 支持更多並發
- 更好的事務管理
- 更強大的搜索功能

ChromaDB → Milvus/Weaviate
- 更高的向量搜索性能
- 分散式存儲
- 更好的可擴展性

文件存儲 → S3/對象存儲
- 支持分散式存儲
- 自動備份
- 更好的可靠性
