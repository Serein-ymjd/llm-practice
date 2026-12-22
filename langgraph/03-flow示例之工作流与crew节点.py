import os
from crewai.flow.flow import Flow, listen, start
from dotenv import load_dotenv
from models import call_llm,get_llm
from crewai import Agent, LLM, Task, Crew, Process

load_dotenv()


class ExampleFlow(Flow):
    @start()
    def generate_city(self):
        """流程入口：生成随机城市"""
        print("Starting flow")
        print(f"Flow State ID: {self.state['id']}")

        res = call_llm("推荐一个旅游城市，只输出城市名，不要再啰嗦")
        random_city = res
        self.state["city"] = random_city
        print(f"Random City: {random_city}")
        return random_city

    @listen(generate_city)
    def generate_fun_fact(self, random_city):
        """监听上一节点完成，生成城市趣事"""

        fun_fact = call_llm(f"告诉我一个关于{random_city}的趣事")
        self.state["fun_fact"] = fun_fact
        return fun_fact

    @listen("generate_fun_fact")
    def my_crew(self, fun_fact):
        """Flow节点内部调用Crew智能体团队"""
        print("\n【Crew子团队执行】")
        planner = Agent(
            role="趣事总结助手",
            goal="对趣事做总结，用一句话输出",
            backstory="你有15年文本总结经验",
            llm=get_llm()
        )
        task1 = Task(
            description=f"需求：这是一段趣事的内容：{fun_fact}，请用一句话（30个字以内）输出总结",
            agent=planner,
            expected_output="30个字以内的中文"
        )
        crew1 = Crew(agents=[planner], tasks=[task1])
        plan_content = crew1.kickoff()
        print("Crew执行完成！")
        return plan_content


if __name__ == "__main__":
    flow = ExampleFlow()
    flow.plot("first_crewai_flow.html")  # 生成html流程图文件
    result = flow.kickoff()
    print(f"Generated fun fact: {result}")
