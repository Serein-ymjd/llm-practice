from conf import get_lc_llm_client
#1.  构造llm模型的client
# client = ChatOpenAI(
#     api_key = os.getenv(MINIMAX_KEY_NAME),
#     base_url = os.getenv(MINIMAX_BASE_URL),
#     model = MINIMAX_MODEL_NAME,
#     temperature=0.7
# )
client = get_lc_llm_client()

# 2. 提示词的消息
prompt = [
    ("system","你是翻译小助手,可以将中文翻译成英文"),
    ("human","今天开始学习langchain")
]

# 3.执行
print( client.invoke(prompt).content )