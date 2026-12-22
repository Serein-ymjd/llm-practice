import smtplib
from email.message import EmailMessage
from email.utils import formataddr

from crewai.flow import start, router, listen
from pydantic import BaseModel, Field
from models import get_llm
from crewai import Agent, Task, Flow, Crew, Process

llm = get_llm()

class LeadScore(BaseModel):
    score: int = Field(ge=0, le=100, description="线索质量分，0-100")
    reason: str = Field(description="评分依据，一句话")
    recommended_action: str = Field(description="建议动作：contact / nurture / archive")

scorer_agent = Agent(
    role="销售线索评分专员",
    goal="基于公司规模、行业匹配度和信号强度对线索打分",
    backstory="你每天处理上百条线索，打分标准稳定，不因单条线索的情绪描述而抬高分数。",
    verbose=True,
    llm=llm,
)

email_agent = Agent(
    role="个性化触达邮件撰写人",
    goal="为高分线索撰写首封触达邮件",
    backstory="你写邮件从不群发模板，总能抓住线索中最相关的一个痛点展开。",
    verbose=True,
    llm=llm,
)
score_task = Task(
    description="""线索信息：{lead_info}
请评分并给出建议动作。评分标准：
- 行业匹配 0-40
- 规模匹配 0-30
- 近期信号强度 0-30""",
    expected_output="LeadScore 结构",
    agent=scorer_agent,
    output_pydantic=LeadScore,
)

class LeadFlow(Flow):
    @start()
    def score_lead(self):
        crew = Crew( tasks=[score_task], verbose=False,process=Process.sequential)
        result = crew.kickoff(inputs={"lead_info": self.state["lead_info"]})
        self.state["score"] = result.pydantic.score
        self.state["score_reason"] = result.pydantic.reason
        self.state["recommended_action"] = result.pydantic.recommended_action
        return "high" if result.pydantic.score >= 70 else "low"

    @router(score_lead)
    def route_by_score(self, branch: str):
        return branch

    @listen("high")
    def write_email(self):
        email_task = Task(
            description="""为以下线索写一封不超过 120 词的英文触达邮件。
        线索：{lead_info}
        评分理由：{score_reason}
        要求：第一句必须引用一个具体的线索信号，不要通用开场白。

        邮件发送者签名：
        - 发送者： 九维AI
        - 发送日期： 2026-12-20
        """,
            expected_output="邮件正文（含主题行） 和邮件发送者签名。",
            agent=email_agent,
        )
        crew = Crew(tasks=[email_task], verbose=False)
        # 关键修改：显式构造 dict，而不是直接传 self.state
        result = crew.kickoff(inputs={
            "lead_info": self.state["lead_info"],
            "score_reason": self.state["score_reason"],
        })
        self.state["email_content"] = str(result)

    @listen(write_email)
    def send_email(self):

        sender_email = os.getenv("MAIL_ACCOUNT", "<your-account>@163.com")
        auth_code = os.getenv("MAIL_AUTH_CODE", "")

        receiver_email = self.state["lead_email"]
        content = self.state["email_content"]
        lines = content.splitlines()
        subject = "九维AI商务合作邀请"
        if lines and lines[0].strip().lower().startswith("subject:"):
            subject = lines[0].split(":", 1)[1].strip()
            content = "\n".join(lines[1:]).strip()
        message = EmailMessage()
        message["From"] = formataddr(("九维AI", sender_email))
        message["To"] = receiver_email
        message["Subject"] = subject
        message.set_content(content)
        try:
            with smtplib.SMTP_SSL("smtp.163.com", 465) as smtp:
                smtp.login(sender_email, auth_code)
                smtp.send_message(message)
            self.state["email"] = content
            self.state["send_status"] = "success"
            print("邮件发送成功！")
        except Exception as e:
            self.state["send_status"] = "failed"
            print("邮件发送失败：", e)
            raise

    @listen("low")
    def archive_lead(self):
        self.state["email"] = None
        self.state["send_status"] = "archived"
        print("线索评分较低，已归档，不发送邮件")



flow = LeadFlow()

# 工作流执行时，通过inputs传入字典，字典key即为工作中state的字段或键
flow.kickoff(inputs={
    "lead_info": "公司：某新能源车企，员工约 800 人；近期新闻：刚完成 C 轮 5 亿元融资，正在扩招海外市场团队。",
    "lead_email":"<receiver>@163.com"
})

print("score:", flow.state["score"], "| action:", flow.state["recommended_action"])
if flow.state.get("send_status") == "success":
    print("\n--- 邮件已成功发送 ---")
    print(flow.state["email"])

elif flow.state.get("send_status") == "archived":
    print("\n--- 低分线索，已归档 ---")
