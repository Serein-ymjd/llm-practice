"""
DataTime
"""

from langchain_core.prompts import PromptTemplate
from langchain.output_parsers import DatetimeOutputParser
from conf import get_lc_llm_client


prompt_template_str = """


请回答用户的问题:{q} ,:

{date_time_format}
"""
parser = DatetimeOutputParser()
prompt = PromptTemplate.from_template(prompt_template_str,partial_variables={"date_time_format":parser.get_format_instructions()})



llm = get_lc_llm_client()

chain = prompt | llm | parser

print(chain.invoke(dict(q="中华人民共和国成立时间",
                        date_time_format=parser.get_format_instructions())))




