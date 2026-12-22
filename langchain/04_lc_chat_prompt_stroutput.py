from langchain_core.prompts import ChatPromptTemplate,\
    SystemMessagePromptTemplate,HumanMessagePromptTemplate
from conf import get_lc_llm_client
from langchain_core.output_parsers.string import StrOutputParser
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage

client = get_lc_llm_client()
#使用不同角色信息的类,构造聊天的消息列表,content中不能包含{}变量
# messages=[
#     SystemMessage(content="作为翻译助手,请将用户输入的内容翻译成中文"),
#     HumanMessage(content="hi,apple")
# ]
# print(client.invoke(messages).content)
#聊天的提示词模板,支持不同的角色信息

#如果在提示词模板中,使用不同角色的消息,同时消息文本包含变量时,必须借助消息模板.等价于元组
prompt = ChatPromptTemplate(
    [
        # ("system","作为翻译助手,请将用户输入的内容翻译成{language}"),
        #提示词模板中的变量,格式的方式,默认f-string表示字符串格式化方式"{text}".format(text="123")
        # SystemMessagePromptTemplate.from_template("作为翻译助手,请将用户输入的内容翻译成{language}"),
        # # ("human","{text}")
        # HumanMessagePromptTemplate.from_template("{text}")
        SystemMessagePromptTemplate.from_template("作为翻译助手,请将用户输入的内容翻译成{{language}}",template_format="mustache"),
        HumanMessagePromptTemplate.from_template("{{text}}",template_format="mustache")
    ],
    input_variables=["language","text"]
)
print(prompt.format(language="英文",text="你好"))

output_parser = StrOutputParser() #定义输出解释器
# resp = client.invoke(prompt.format(language="日文",text="今天我很开心"))
# print(output_parser.invoke(resp)) #提取结果中content内容

#langchain的完整MIO  :  提示词 -> llm  ->output_parse  完整的流程
chain = prompt | client | output_parser   #LCEL 表达式语言

#链的执行,传入模板的变量时,必须通过input参数的dict字典的方式,key是变量名
print(chain.invoke({"language":"日文","text":"今天我很开心"}))
