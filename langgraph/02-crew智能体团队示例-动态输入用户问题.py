from crewai import Agent, LLM, Task, Crew, Process
import os
from dotenv import load_dotenv
from crewai.tools import BaseTool,tool
from pydantic import BaseModel,Field
from openai import OpenAI

load_dotenv(".env")   # ← 必须在读 env 之前

#===================自定义搜索工具============================
class SearchArgModel(BaseModel):
    topic: str = Field(..., description="搜索的话题或任务")


class SearchTool(BaseTool):
    name: str = "SearchTool"
    description: str = "搜索实时的新闻或话题信息"
    args_schema: type[BaseModel] = SearchArgModel

    def _run(self, topic: str) -> str:
        # 自定义爬虫
        client = OpenAI(api_key=(os.getenv("ZQWEN_KEY") or os.getenv("DASHSCOPE_API_KEY") or os.getenv("QWEN_API_KEY") or os.getenv("ZQWEN_API_KEY") or os.getenv("QWEN_KEY_NAME") or ""),
                        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1", max_retries=3)
        messages = [
            {"role": "system", "content": "你是搜索专家，可以帮助用户搜索最新的内容。"},
            {"role": "user", "content": topic}
        ]
        response = client.chat.completions.create(model="qwen4-max", messages=messages)
        if response.choices:
            return response.choices[0].message.content

        return ""


# ===================== 1. 配置大模型 =====================
llm = LLM(
    model="qwen4-max",
    api_key=(os.getenv("ZQWEN_KEY") or os.getenv("DASHSCOPE_API_KEY") or os.getenv("QWEN_API_KEY") or os.getenv("ZQWEN_API_KEY") or os.getenv("QWEN_KEY_NAME") or ""),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    temperature=0.1
)



# ===================== 2. 创建智能体 Agent =====================
# 智能体1：论文信息搜集员
paper_collector = Agent(
    role="信息搜集员",
    goal="搜集用户要求的信息,按格式如下输出：标题、日期、摘要",
    backstory="你是专业的新闻或文章收集专家，只输出简洁的论文信息，不啰嗦",
    llm=llm,
    verbose=True,
    tools = [SearchTool()]
)

# 智能体2：Markdown文档整理师
md_writer = Agent(
    role="Markdown文档整理师",
    goal="把搜集到的论文信息整理成标准Markdown表格",
    backstory="你擅长整理文档，输出美观规范的Markdown格式",
    llm=llm,
)

# ===================== 3. 创建任务 Task =====================
task_collect = Task(
    description="搜集 {n} 篇 {topic}，输出标题、发表日期、核心摘要",
    agent=paper_collector,
    expected_output="{n}条结构化论文信息"
)

task_write_md = Task(
    description="将搜集好的论文信息整理成Markdown表格",
    agent=md_writer,
    expected_output="完整美观的Markdown表格"
)

# ===================== 4. 创建团队 Crew =====================
paper_crew = Crew(
    # agents=[paper_collector, md_writer],
    tasks=[task_collect, task_write_md],
    process=Process("sequential"),  # 串行执行
    verbose=True
)

# ===================== 5. 启动团队执行任务 =====================
if __name__ == "__main__":
    print("🚀 启动 Crew 智能体团队...")
    result = paper_crew.kickoff(inputs={"n":2,"topic":"2026年上半年的最火爆的娱乐新闻"})
    print("\n" + "=" * 60)
    print("✅ 团队任务执行完成！")
    print(result)







