
from fastapi import FastAPI
from langserve import add_routes
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser,JsonOutputParser
from conf import get_lc_llm_client
from langchain_core.runnables import RunnableParallel
client = get_lc_llm_client()

prompt = ChatPromptTemplate([
    (
        "system","你是一名专业的{programmer}程序员。"
    ),
    ("human", "{question}")
])
# output_parser = StrOutputParser()
output_parser = JsonOutputParser()
python_chain = (
    prompt.partial(programmer="Python")| client | output_parser
)
mysql_chain = (prompt.partial(programmer="MySQL")| client| output_parser
)
shell_chain = (
    prompt.partial(programmer="Shell")| client| output_parser
)
chain = RunnableParallel(
    o1=python_chain,
    o2=shell_chain,
    o3=mysql_chain
)
print( chain.invoke({"question":"数据类型有哪些?用json格式输出"}) )
# #链的执行: invoke单输入  batch 批量输入  stream批量输入     stream 流  返回数据块
# print(python_chain.invoke(input={"question":"列出常用的数据类型"}))
#
# for chunk in mysql_chain.stream(input={"question":"列出常用的数据类型"}):
#     print(chunk)
#
# #批量生产问题
# for x in python_chain.batch(input=[{"question":"列出常用的数据类型"},{"question":"什么是闭包"}]):
#     print(x)
#     print('-'*50)

# app = FastAPI(title="程序员问答服务",version="1.0")
# add_routes(app, python_chain, path="/python")
# add_routes(app, mysql_chain, path="/mysql")
# add_routes(app, shell_chain, path="/shell")

# if __name__ == "__main__":
#     import uvicorn
#
#     uvicorn.run(
#         app,
#         host="localhost",
#         port=8001
#     )
