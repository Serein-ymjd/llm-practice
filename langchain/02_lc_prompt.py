from langchain_core.prompts import PromptTemplate

from conf import get_lc_llm_client

client = get_lc_llm_client()
#用户问题的模板
# user_template = "作为专业的程序员,请专业化回答{text}问题"

#创建langchain提供的文本生成模板提示词,支持变量
# prompt = PromptTemplate.from_template(user_template)
# prompt = PromptTemplate(template="作为专业的程序员,请专业化回答{text}问题")
prompt = PromptTemplate(template="{city}天气情况:温度,是否下雨") #问答提示词
#格式化提示词模板,指定模板中变量的值
# output = client.invoke(prompt.format(text="简述langchain0.3和1.4.x的版本区别")).content
# output = client.invoke(prompt.format(text="什么是Milvus")).content
output = client.invoke(prompt.format(city="西安")).content
print(output)
# with open("langchain0.3和1.4.x的版本区别.md","w",encoding="utf-8") as f:
#     f.write(output)