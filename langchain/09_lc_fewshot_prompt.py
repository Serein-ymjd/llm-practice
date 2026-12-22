#少量样本提示词模板

from langchain_core.prompts import FewShotPromptTemplate,PromptTemplate
from conf import get_lc_llm_client
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence
#构建少量样本提示词
fewshot_prompt = FewShotPromptTemplate(
    example_prompt=PromptTemplate.from_template("公式:{x},结果:{y},运算类型:{r}"),
    examples = [{"x":"1+1","y":"2","r":"加法运算"},
                {"x":"1*1","y":"1","r":"乘法运算"},
                {"x":"'A' if else 'B' ","y":"B","r":"三目运行符"},
                {"x":"(lambda x :x.upper())('abc')","y":"ABC","r":"Lambda函数调用"},
                {"x":"if a%2==0: print()","r":"ok"},
                {"x":"while True: print()","r":"ok"},
                ],
    example_separator="\n",
    prefix="你是一个python小天才,如下是示例: 判断输入的语法是否ok",
    suffix="依据用户输入的公式:{input}和结果{output},请给出运算类型:",
    input_variables=["input","output"]
)
fewshot_prompt1 = FewShotPromptTemplate(
    example_prompt=PromptTemplate.from_template("输入语法:{x},验证:{r}"),
    examples = [
                {"x":"if a%2==0: print()","r":"ok"},
                {"x":"while True: print()","r":"ok"},
                {"x":"print(123,encode='utf-8')","r":"error"}
                ],
    example_separator="\n",
    prefix="你是一个python小天才,如下是示例: 判断输入的语法是否ok,并分析原因",
    suffix="依据用户输入的语法:{input},请验证是否ok:",
    input_variables=["input","output"]
)
def abc_test_prompt():
    input = "9%3"
    output="0"
    print(locals())
    print(fewshot_prompt.format(**locals()))
# test_prompt()
llm = get_lc_llm_client()
parser = StrOutputParser()

#通过 RunnableSequence 组成执行序列 和 LCEL的表达式相同 |
chain = RunnableSequence(fewshot_prompt,llm,parser)
chain1 = RunnableSequence(fewshot_prompt1,llm,parser)
# print(chain.invoke(input={"input":" 'True' if [] else 'False'","output":"'False'"}))
# func = lambda x:x.upper()
# ret = func('abc')
# print(ret)
print(chain1.invoke(input={"input":"for i in range()","output":""}))
#练习任务: 将示例提示词和样本数据修改为 输入语法 验证是否ok