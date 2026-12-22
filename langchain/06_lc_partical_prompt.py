from langchain_core.prompts import PromptTemplate
from conf import get_lc_llm_client
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence
from langserve import add_routes
from fastapi import FastAPI


prompt_template = PromptTemplate(template ="请依据{type},描述100字以内的{content}",
                                 input_variables=["type","content"])
# .format() 必须为所有变量提供键值
prompt1 =  prompt_template.partial(type="搞笑") #只格式化部分的变量
prompt2 =  prompt_template.partial(type="古代") #只格式化部分的变量

client = get_lc_llm_client()
# print(client.invoke(prompt1.format(content="文章")).content)
# print("-"*50)
# print(client.invoke(prompt2.format(content="笑话")).content)

str_output_parser = StrOutputParser() #创建字符串解析器
chain1 = prompt1 | client | str_output_parser
chain2 = RunnableSequence(prompt2,chain1,str_output_parser)
# print(chain1,type(chain1))

#执行链
# print(chain1.invoke(input={"content":"爱情故事"}))
# print(chain2.invoke(input={"content":"爱情故事"}))

app = FastAPI(title="写作AI服务",version="0.1")
#将链 添加到app接口服务上
add_routes(app,chain1,path="/l1")
add_routes(app,chain2,path="/l2")

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app,host="localhost",port=8000)