from langchain_qdrant import QdrantVectorStore
from langchain_openai import OpenAIEmbeddings
from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance

# 定义向量模型： Ollama本地的
embeddings = OpenAIEmbeddings(base_url="http://localhost:11434/v1",
                              api_key="disen", model="modelscope.cn/Embedding-GGUF/bge-m3-gguf:latest",
                              tiktoken_enabled=False,
                              check_embedding_ctx_length=False)


# 静态方法方式创建向量库, 集合名自动创建
vdb = QdrantVectorStore(
                        QdrantClient(url="http://<internal-host>"),
                         collection_name="consultation",
                        embedding=embeddings,
                        distance=Distance.EUCLID)

# 转成检索器
retriever = vdb.as_retriever(search_kwargs={"k": 3})
for d in retriever.invoke("什么是儿童多动症?"):
    print(d.metadata['answer'])