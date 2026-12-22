import json

from langchain_core.documents import Document
from langchain_qdrant import QdrantVectorStore
from langchain_openai import OpenAIEmbeddings
from qdrant_client.models import Distance
from torch.nn.modules import distance

# 定义向量模型： Ollama本地的
embeddings = OpenAIEmbeddings(base_url="http://localhost:11434/v1",
                              api_key="disen", model="modelscope.cn/Embedding-GGUF/bge-m3-gguf:latest",
                              tiktoken_enabled=False,
                              check_embedding_ctx_length=False)

# 3. 加载数据并词嵌入
documents = []
for row in  json.load(open("consultation.json", "r", encoding="utf-8")):
    documents.append(Document(page_content=row['question'],
                              metadata={"answer": row['answer'],
                                        "source": "consultation.json"}))

# print(documents)

# 静态方法方式创建向量库, 集合名自动创建
vdb = QdrantVectorStore.from_documents(documents,
                                       embeddings,
                                       collection_name="consultation",
                                       url="http://<internal-host>",
                                       distance=Distance.EUCLID,
                                       timeout=30,
                                       force_recreate=True)

print("----创建向量库成功.--")