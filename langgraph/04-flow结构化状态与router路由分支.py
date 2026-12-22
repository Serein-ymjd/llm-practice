from crewai.flow.flow import Flow, listen, router, start
from pydantic import BaseModel
import random

class ExampleState(BaseModel):
    success_flag: bool = False


class RouterFlow(Flow[ExampleState]):
    @start()
    def start_method(self):
        print("流程开始")
        random_boolean = random.choice([True, False])
        self.state.success_flag = random_boolean

    @router(start_method)
    def branch_router(self):
        """路由：根据state的值选择分支"""
        if self.state.success_flag:
            return "success"
        else:
            return "failed"

    @listen("success")
    def success_branch(self):
        print("✅ 执行成功分支")

    @listen("failed")
    def fail_branch(self):
        print("❌ 执行失败分支")


if __name__ == "__main__":
    flow = RouterFlow()
    flow.kickoff()
