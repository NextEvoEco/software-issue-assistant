# LLM 提供者抽象層設計

**最後更新**：2026-07-29  
**版本**：0.1.0

---

## 設計目標

1. 支持多個 LLM 提供者（OpenAI, Anthropic, Ollama 等）
2. 輕鬆切換提供者，無需修改核心代碼
3. 統一的接口，隱藏提供者差異
4. 支持運行時配置選擇
5. 可擴展的架構，支持新提供者

---

## 抽象基類設計

### LLMProvider 抽象基類

位置：app/services/llm/base.py

```python
from abc import ABC, abstractmethod

class LLMProvider(ABC):
    
    @abstractmethod
    async def generate(
        self,
        question: str,
        context: str,
        temperature: float = 0.7,
        max_tokens: int = 2048,
        **kwargs
    ) -> str:
        """
        生成回答
        
        參數：
        - question: 用戶提問
        - context: 檢索到的上下文
        - temperature: 模型溫度（0-1），控制隨機性
        - max_tokens: 最大生成令牌數
        
        返回：
        - 生成的回答文本
        """
        pass
    
    @property
    @abstractmethod
    def provider_name(self) -> str:
        """返回提供者名稱（openai, anthropic, ollama 等）"""
        pass
    
    @property
    @abstractmethod
    def model_name(self) -> str:
        """返回當前使用的模型名稱"""
        pass
```

### EmbeddingProvider 抽象基類

位置：app/services/embedding/base.py

```python
from abc import ABC, abstractmethod
from typing import List

class EmbeddingProvider(ABC):
    
    @abstractmethod
    async def embed(self, text: str) -> List[float]:
        """
        生成文本的嵌入向量
        
        參數：
        - text: 要嵌入的文本
        
        返回：
        - 嵌入向量（浮點數列表）
        """
        pass
    
    @abstractmethod
    async def embed_batch(self, texts: List[str]) -> List[List[float]]:
        """
        批量生成嵌入向量
        
        參數：
        - texts: 文本列表
        
        返回：
        - 嵌入向量列表
        """
        pass
    
    @property
    @abstractmethod
    def embedding_dimension(self) -> int:
        """返回嵌入向量的維度"""
        pass
```

---

## 提供者實現

### OpenAI 提供者

位置：app/services/llm/openai_provider.py

責任：
- 調用 OpenAI API
- 處理速率限制
- 管理 API 金鑰

支持的模型：
- gpt-4
- gpt-4-turbo
- gpt-3.5-turbo

配置參數：
- OPENAI_API_KEY
- LLM_MODEL (默認: gpt-3.5-turbo)

### Anthropic 提供者

位置：app/services/llm/anthropic_provider.py

責任：
- 調用 Anthropic API
- 處理速率限制
- 管理 API 金鑰

支持的模型：
- claude-3-opus
- claude-3-sonnet
- claude-3-haiku

配置參數：
- ANTHROPIC_API_KEY
- LLM_MODEL (默認: claude-3-sonnet)

### Ollama 提供者（未來預留）

位置：app/services/llm/ollama_provider.py

責任：
- 調用本地 Ollama 服務
- 管理連接
- 支持本地開源模型

支持的模型：
- llama2
- mistral
- neural-chat
- 其他本地模型

配置參數：
- OLLAMA_BASE_URL (默認: http://localhost:11434)
- LLM_MODEL

---

## 嵌入提供者實現

### OpenAI 嵌入提供者

位置：app/services/embedding/openai_embedding.py

模型：
- text-embedding-3-small
- text-embedding-3-large

維度：
- text-embedding-3-small: 1536
- text-embedding-3-large: 3072

### 本地嵌入提供者（未來預留）

使用 HuggingFace 模型或其他開源嵌入模型

---

## 工廠模式實現

位置：app/services/llm/provider_factory.py

```python
class LLMProviderFactory:
    """LLM 提供者工廠"""
    
    _providers: Dict[str, Type[LLMProvider]] = {}
    
    @classmethod
    def register(
        cls,
        name: str,
        provider_class: Type[LLMProvider]
    ):
        """註冊新提供者"""
        cls._providers[name] = provider_class
    
    @classmethod
    def create(
        cls,
        provider_name: str,
        **kwargs
    ) -> LLMProvider:
        """創建提供者實例"""
        if provider_name not in cls._providers:
            raise ValueError(f"未知提供者: {provider_name}")
        return cls._providers[provider_name](**kwargs)
    
    @classmethod
    def list_providers(cls) -> List[str]:
        """列出所有已註冊提供者"""
        return list(cls._providers.keys())
```

### 提供者註冊

位置：app/main.py（應用啟動時）

```python
from app.services.llm.provider_factory import LLMProviderFactory
from app.services.llm.openai_provider import OpenAIProvider
from app.services.llm.anthropic_provider import AnthropicProvider

# 註冊提供者
LLMProviderFactory.register("openai", OpenAIProvider)
LLMProviderFactory.register("anthropic", AnthropicProvider)
# LLMProviderFactory.register("ollama", OllamaProvider)  # 未來啟用
```

---

## 配置管理

位置：app/config.py

```python
class Settings(BaseSettings):
    # LLM 提供者選擇
    LLM_PROVIDER: str = "openai"  # openai | anthropic | ollama
    LLM_MODEL: str = "gpt-3.5-turbo"
    
    # OpenAI 配置
    OPENAI_API_KEY: str = ""
    OPENAI_API_BASE: str = "https://api.openai.com/v1"
    
    # Anthropic 配置
    ANTHROPIC_API_KEY: str = ""
    
    # Ollama 配置
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    
    # 嵌入模型配置
    EMBEDDING_PROVIDER: str = "openai"
    EMBEDDING_MODEL: str = "text-embedding-3-small"
```

---

## 使用示例

### 在服務中使用

```python
from app.services.llm.provider_factory import LLMProviderFactory
from app.config import settings

# 創建 LLM 提供者
llm_provider = LLMProviderFactory.create(
    settings.LLM_PROVIDER,
    api_key=settings.OPENAI_API_KEY,
    model_name=settings.LLM_MODEL
)

# 生成回答
answer = await llm_provider.generate(
    question="什麼是 Python？",
    context="Python 是一種編程語言..."
)
```

### 在 API 端點中使用

```python
from fastapi import APIRouter, Depends

router = APIRouter()

async def get_llm_provider(settings: Settings = Depends()):
    return LLMProviderFactory.create(
        settings.LLM_PROVIDER,
        api_key=...
    )

@router.post("/ask")
async def ask(
    question: str,
    llm_provider: LLMProvider = Depends(get_llm_provider)
):
    answer = await llm_provider.generate(...)
    return {"answer": answer}
```

---

## 錯誤處理

每個提供者應實現以下異常處理：

```python
class LLMProviderError(Exception):
    """LLM 提供者通用錯誤"""
    pass

class APIKeyError(LLMProviderError):
    """API 金鑰錯誤"""
    pass

class RateLimitError(LLMProviderError):
    """速率限制錯誤"""
    pass

class ModelNotFoundError(LLMProviderError):
    """模型不存在"""
    pass
```

---

## 未來擴展

### 添加新提供者的步驟

1. 創建新文件：app/services/llm/{provider_name}_provider.py
2. 實現 LLMProvider 抽象基類
3. 在 provider_factory.py 中註冊
4. 在 config.py 中添加配置參數
5. 編寫單元測試
6. 更新 API 文檔

### 支持流式回應

未來可添加流式生成支持：

```python
class LLMProvider(ABC):
    async def generate_stream(
        self,
        question: str,
        context: str,
    ) -> AsyncIterator[str]:
        """流式生成回答，逐字符返回"""
        pass
```

### 支持函數調用

未來可添加工具調用支持（OpenAI function calling）

### 支持視覺模型

未來可添加多模態支持（圖像理解）
