from crewai import Flow
from crewai.flow.flow import start,listen,and_


from pydantic import BaseModel

class MyFlowState(BaseModel):
    nums: tuple=()
    result: str=""


class MyFlow(Flow[MyFlowState]):
    @start()
    def my_start(self):
        self.state.nums= 1,2,3,4

    @start()
    def my_start2(self):
        self.state.result = "生成的是元组数列"

    @listen(and_(my_start, my_start2))
    def my_process_data(self):
        # datas 只能接收最后一个my_start2 返回的结果
        return self.state

if __name__ == '__main__':
    f = MyFlow()
    result = MyFlow().kickoff()
    # 工作流最后一个节点的返回结果
    print("最终结果: ", result)


