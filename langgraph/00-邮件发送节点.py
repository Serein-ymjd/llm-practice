import os

from pydantic import BaseModel, Field
from crewai import Agent, Task, Crew, Process, LLM

llm = LLM(
    model="qwen4-max",
    api_key=(os.getenv("ZQWEN_KEY") or os.getenv("DASHSCOPE_API_KEY") or os.getenv("QWEN_API_KEY") or os.getenv("ZQWEN_API_KEY") or os.getenv("QWEN_KEY_NAME") or ""),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    temperature=0.1,
)


class SEOReview(BaseModel):
    keyword_density_ok: bool
    title_has_primary_keyword: bool
    improvement_notes: str = Field(description="不超过 3 条可执行修改建议")


researcher = Agent(
    role="内容研究员",
    goal="围绕主题收集 5-7 个可引用的要点",
    backstory="你写研究简报只保留事实和数字，从不堆砌形容词。",
    verbose=True,
    llm=llm,
)

writer = Agent(
    role="博客撰稿人",
    goal="基于研究简报写出结构清晰的博客草稿",
    backstory="你擅长把要点组织成“问题—分析—建议”的结构，段落简短。",
    verbose=True,
    llm=llm,
)

seo_reviewer = Agent(
    role="SEO 编辑",
    goal="检查草稿是否满足基本 SEO 要求并给出修改建议",
    backstory="你只关注三件事：主关键词是否出现在标题、密度是否在 1%-2% 之间、H2/H3 是否覆盖搜索意图。",
    verbose=True,
    llm=llm,
)

research_task = Task(
    description="主题：{topic}。输出 5-7 条研究要点，每条不超过 40 字。",
    expected_output="编号要点列表。",
    agent=researcher,
)

write_task = Task(
    description="""基于研究要点写一篇 600-800 词的博客草稿。
主关键词：{primary_keyword}
研究要点：
{research_task.output}""",
    expected_output="Markdown 格式博客草稿。",
    agent=writer,
    context=[research_task],
    output_file="output/blog_draft.md",
)

seo_task = Task(
    description="""审核以下草稿，主关键词：{primary_keyword}。
草稿：
{write_task.output}
请按 SEOReview 结构输出。""",
    expected_output="SEOReview 结构",
    agent=seo_reviewer,
    context=[write_task],
    output_pydantic=SEOReview,
)

crew = Crew(
    agents=[researcher, writer, seo_reviewer],
    tasks=[research_task, write_task, seo_task],
    process=Process.sequential,
    verbose=True,
)

result = crew.kickoff(inputs={
    "topic": "AI Agent 在企业客户支持中的落地路径",
    "primary_keyword": "AI 客户支持",
})
print("SEO 审核结果：", result.pydantic)
print("草稿已写入 output/blog_draft.md")