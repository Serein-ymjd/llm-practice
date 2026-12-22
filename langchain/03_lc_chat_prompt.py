from langchain_core.prompts import ChatPromptTemplate

from conf import get_lc_llm_client

client = get_lc_llm_client()

#聊天的提示词模板,支持不同的角色信息
prompt = ChatPromptTemplate(
    [
        ("system","作为翻译助手,请将用户输入的内容翻译成{language}"),
        ("human","{text}")
    ],
    input_variables = ["language","text"]
)
content = client.invoke(prompt.format(language="日文",text="今天我很开心")).content
print(content)