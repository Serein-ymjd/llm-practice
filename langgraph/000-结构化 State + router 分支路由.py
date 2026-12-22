# example_4_investment_memo.py
import os

from pydantic import BaseModel, Field
from crewai import Agent, Task, Crew, Process, LLM

llm = LLM(
    model="qwen4-max",
    api_key=(os.getenv("ZQWEN_KEY") or os.getenv("DASHSCOPE_API_KEY") or os.getenv("QWEN_API_KEY") or os.getenv("ZQWEN_API_KEY") or os.getenv("QWEN_KEY_NAME") or ""),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    temperature=0.1,
)


class InvestmentMemo(BaseModel):
    rating: str = Field(description="买入 / 持有 / 卖出")
    thesis: str = Field(description="核心逻辑，不超过 150 字")
    top_risks: list[str] = Field(description="前 3 大风险")


fundamentals_agent = Agent(
    role="基本面分析师",
    goal="从财报数据判断公司估值与盈利质量",
    backstory="你只看数字，不关心股价短期波动。",
    verbose=True,
    llm=llm,
    allow_delegation=False,
)

technicals_agent = Agent(
    role="技术面分析师",
    goal="识别关键价格区间与趋势信号",
    backstory="你相信价格包含信息，但从不把技术面当作唯一依据。",
    verbose=True,
    llm=llm,
    allow_delegation=False,
)

macro_agent = Agent(
    role="宏观策略师",
    goal="判断行业与宏观环境对该标的的顺风/逆风",
    backstory="你习惯先看利率、政策与供需，再看个股。",
    verbose=True,
    llm=llm,
    allow_delegation=False,
)

pm_agent = Agent(
    role="组合经理",
    goal="综合多路分析，给出明确评级与风控要点",
    backstory="你从不和稀泥，评级必须明确，风险必须可量化。",
    verbose=True,
    llm=llm,
)

fund_task = Task(
    description="标的：{ticker}。分析最近 4 个季度营收、利润率、现金流与估值水平。",
    expected_output="基本面分析简报，含关键数字。",
    agent=fundamentals_agent,
    async_execution=True,
)

tech_task = Task(
    description="标的：{ticker}。识别支撑/阻力位与近期趋势方向。",
    expected_output="技术面简报，含具体价位。",
    agent=technicals_agent,
    async_execution=True,
)

macro_task = Task(
    description="标的：{ticker}。分析所属行业政策与宏观周期位置。",
    expected_output="宏观与行业简报。",
    agent=macro_agent,
    async_execution=True,
)

memo_task = Task(
    description="""综合以下三路分析，输出投资备忘录。
基本面：
{fund_task.output}
技术面：
{tech_task.output}
宏观：
{macro_task.output}
要求：评级必须明确；若三路信号冲突，优先以基本面为主要依据并说明分歧。""",
    expected_output="InvestmentMemo 结构",
    agent=pm_agent,
    context=[fund_task, tech_task, macro_task],
    output_pydantic=InvestmentMemo,
)

crew = Crew(
    agents=[fundamentals_agent, technicals_agent, macro_agent, pm_agent],
    tasks=[fund_task, tech_task, macro_task, memo_task],
    process=Process.sequential,   # 前三个 async 并行，memo 等待三者完成
    verbose=True,
)

result = crew.kickoff(inputs={"ticker": "NVDA"})
memo = result.pydantic
print(f"评级：{memo.rating}\n逻辑：{memo.thesis}\n风险：{memo.top_risks}")