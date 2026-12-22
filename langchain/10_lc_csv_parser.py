"""
测试vsc 数据的解析 (llm输出的数据解析)
CSV:  逗号分隔值
数据样式: a,b,c,d
"""
from conf import get_lc_llm_client
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser,CommaSeparatedListOutputParser
llm = get_lc_llm_client()

prompt = ChatPromptTemplate.from_messages(
    [
        ("system","你作为一名专业程序员"),
        ("human","{input}")
    ]
)

parser = CommaSeparatedListOutputParser()
parser2 = StrOutputParser()

chain = prompt | llm | parser
chain2 = prompt | llm | parser2

# 将llm输出的文本,将文本中的逗号分隔,返回list列表
resp = chain.invoke({"input":"列出python中所有可迭代的数据类型,结果使用逗号分隔"})
print(resp)
resp1 = chain2.invoke({"input":"列出python中三个可迭代的数据类型,结果使用逗号分隔"})
print(resp1)