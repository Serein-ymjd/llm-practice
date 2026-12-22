from crewai.flow.flow import Flow, start, listen
from crewai.flow.persistence import persist
from crewai.flow.persistence.sqlite import SQLiteFlowPersistence
from pydantic import BaseModel

class CounterState(BaseModel):
    id: str = ""  # 自动生成uuid
    counter: int = 0

@persist(persistence=SQLiteFlowPersistence("test09.db"))
class CounterFlow(Flow[CounterState]):
    @start()
    def step_one(self):
        self.state.counter += 1
        return self.state.counter

    @listen(step_one)
    def step_two(self, prev):
        if prev==1:
            raise RuntimeError("counter 第一次执行模拟异常")   # 故意触发异常
        return prev + 1


# flow1 = CounterFlow()
# try:
#     flow1.kickoff()
# except Exception as e:
#     print(f"Flow 异常：{e}")
#     saved_state_id = flow1.state.id   # 异常前已持久化的状态 ID
#     print(saved_state_id, "/", flow1.flow_id)

# 恢复：从已保存的状态继续
flow2 = CounterFlow()
# 使用restore_from_state_id 指定状态ID，状态中的数据恢复到当前这个节点
# 从开始节点执行
result = flow2.kickoff(restore_from_state_id="aba79c7c-1317-4d1f-a734-82074ba62f31")
print("最终结果: ", result)