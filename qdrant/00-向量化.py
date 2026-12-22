import json

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from qdrant_client import QdrantClient
from langchain_qdrant import QdrantVectorStore
from langchain_openai import OpenAIEmbeddings
from qdrant_client.models import Distance

# 定义向量模型，Ollama本地模型
embedding = OpenAIEmbeddings(base_url="http://localhost:11434/v1",
                             api_key="jiana", model="modelscope.cn/Embedding-GGUF/bge-m3-gguf:latest",
                             check_embedding_ctx_length=False)

# 1. 连接自己docker部署的qdrant向量数据库
client = QdrantClient(url="http://<internal-host>",
                      prefer_grpc=True, timeout=30)

# pip install fastembed
# print(client.query("text", "text"))

# 2. 创建QdrantVectorStore向量存储器
# vdb = QdrantVectorStore(
#     client=client,
#     collection_name="consultation",
#     embedding=embedding,
#     distance=Distance.EUCLID
# )

# 3. 加载数据并词嵌入
document = []
for row in json.load(open("consultation.json", "r", encoding="utf-8")):
    document.append(Document(page_content=row["question"],
                             metadata={"answer": row["answer"], "source": "consultation.json"}))

# print(document)

# 静态方法方式创建向量库，集合名自动创建
vdb = QdrantVectorStore.from_documents(document, embedding, url="http://<internal-host>",prefer_grpc=True, timeout=30, collection_name="consultation",distance=Distance.COSINE,force_recreate=True)
print("------创建向量库成功-----")