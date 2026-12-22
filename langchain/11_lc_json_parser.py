"""
json数据输出解析
"""
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate,HumanMessagePromptTemplate
from langchain_core.messages import SystemMessage
from conf import get_lc_llm_client

llm = get_lc_llm_client()

prompt = ChatPromptTemplate.from_messages(
    [
        SystemMessage(content="你作为一名专业的医生"),
        HumanMessagePromptTemplate.from_template("{msg}")
    ]
)

parser = JsonOutputParser()

chain = prompt | llm | parser

#dict(k=v,k2=v2...)

#json输出解析,将json格式的字符串转成dict字典,相当于json.loads("{..}")
print(chain.invoke(dict(msg="我肚子疼好久,一阵阵的疼,怎么办,\n请将问题q和答案a以json格式回答上来")))