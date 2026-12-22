from langchain_core.prompts import FewShotPromptTemplate,PromptTemplate
from conf import get_lc_llm_client
prompt =  FewShotPromptTemplate(
    #提示样式数据
    examples=[
        {"sinput":"1+1","soutput":"2","stype":"加法运算"},
        {"sinput":"3*3","soutput":"9","stype":"乘法运算"},
    ],
    #样本数据的提示词,其中的变量,是对齐examples给出数据的key
    example_prompt=PromptTemplate.from_template("公式:{sinput},计算结果:{soutput},运算类型:{stype}"),
    example_separator="\n",#样式数据的分隔符

    prefix="作为数学计算高手",#前缀,定义角色和背景
    suffix="请依据用户提供的公式:{input}和结果{output},请给出运算类型。",#后缀,描述用户的问题和需求
    input_variables=["input","output"] #suffix提示词中包含的变量
)
# print(prompt.format(input="9/3",output ="3" ))
print(get_lc_llm_client().invoke(prompt.format(input="9/3",output="3")).content)