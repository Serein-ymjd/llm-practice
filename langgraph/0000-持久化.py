import os

from crewai import Agent, Task, Crew, Process, LLM

llm = LLM(
    model="qwen4-max",
    api_key=(os.getenv("ZQWEN_KEY") or os.getenv("DASHSCOPE_API_KEY") or os.getenv("QWEN_API_KEY") or os.getenv("ZQWEN_API_KEY") or os.getenv("QWEN_KEY_NAME") or ""),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    temperature=0.1,
)

analyst = Agent(
    role="高级数据分析师",
    goal="基于销售数据回答业务问题，并说明分析口径",
    backstory="你每次分析前都会先写计划，遇到数据异常会先停下来确认口径，而不是强行给结论。",
    verbose=True,
    llm=llm,
)

analysis_task = Task(
    description="""业务问题：{question}
数据背景：{data_context}
要求：
1. 先列出分析计划（不超过 5 步），再执行。
2. 每一步写明使用的字段和判断标准。
3. 如果数据不足以支撑结论，明确指出缺失项，不要编造。""",
    expected_output="一份含分析计划、执行过程与结论的数据分析报告。",
    agent=analyst,
)

crew = Crew(
    agents=[analyst],
    tasks=[analysis_task],
    process=Process.sequential,
    planning=True,          # 1.14.6 中 Crew 级 planning 更稳定
    planning_llm=llm,       # 用同一套 qwen 配置做规划，避免走默认 OpenAI
    verbose=True,
)

result = crew.kickoff(inputs={
    "question": "上季度哪个渠道的 ROI 最低，可能的原因是什么？",
    "data_context": "字段：channel, spend, revenue, impressions, conversions；时间范围：2025-Q1。",
})
print(result)