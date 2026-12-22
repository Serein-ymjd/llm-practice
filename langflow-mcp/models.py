import os
import inspect
from langchain_community.embeddings.dashscope import BATCH_SIZE
from langchain_openai import ChatOpenAI
from openai import  OpenAI
# os.environ['ZQWEN_KEY'] = (os.getenv("ZQWEN_KEY") or os.getenv("DASHSCOPE_API_KEY") or os.getenv("QWEN_API_KEY") or os.getenv("ZQWEN_API_KEY") or os.getenv("QWEN_KEY_NAME") or "")
os.environ['ZQWEN_KEY'] = (os.getenv("ZQWEN_KEY") or os.getenv("DASHSCOPE_API_KEY") or os.getenv("QWEN_API_KEY") or os.getenv("ZQWEN_API_KEY") or os.getenv("QWEN_KEY_NAME") or "")
QWEN_KEY_NAME = "ZQWEN_KEY"
QWEN_BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
QWEN_MAX_MODEL = "qwen3.8-max"
QWEN_DEEPSEEK_V4_MODEL = "deepseek-v4.1-flash"
QWEN_DEEPSEEK_V4_PRO_MODEL = "deepseek-v4-pro"
QWEN_EMBEDDING_MODEL = "qwen3.7-text-embedding" # qwen3.7-text-embedding,qwen3.7-text-embedding-flash
QWEN_RERANK_MODEL = "qwen3.7-text-rerank" # gte-rerank-v2, qwen3.7-text-rerank


def get_lc_qwen_llm_client(model_name=QWEN_KEY_NAME,temperature=0.7):
    return ChatOpenAI(api_key=os.getenv(QWEN_KEY_NAME),
    base_url = QWEN_BASE_URL,
    model = QWEN_MAX_MODEL,
    temperature = 0.7,
    max_tokens = 8000)
def get_qwen_client():
    return OpenAI(api_key=os.getenv(QWEN_KEY_NAME),base_url=QWEN_BASE_URL)
def get_lc_qwen_llm_by_stream(model_name: str = QWEN_KEY_NAME, temperature: int = 0):
    return ChatOpenAI(
        api_key=os.getenv(QWEN_KEY_NAME),
        base_url=QWEN_BASE_URL,
        model=model_name,
        temperature=temperature,
        streaming=True
    )



