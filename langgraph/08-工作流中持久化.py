from pydantic import BaseModel
from crewai.flow.flow import start, listen, and_
from crewai import Flow

from crewai.flow.persistence.sqlite import SQLiteFlowPersistence
from crewai.flow.persistence import persist
import os
from random import randint, choice

# 声明工作流状态存储的位置
db_path = os.path.join(os.getcwd(), "crewai.db")

class WorkFlowState(BaseModel):
    raw_text: str = ""
    draft_content: str = ""
    review_count: int = 2


persistence = SQLiteFlowPersistence(db_path)

@persist(persistence=persistence)
class DemoWorkFlow(Flow[WorkFlowState]):
    # 两个节点并行开始
    @start()
    def load_source_data(self):
        print("[load_source_data] 加载原始数据")
        # self.state.raw_text = "大模型工作流的示例文本内容"
        if self.state.raw_text == "":
            self.state.raw_text = choice(['查询用户信息', '删除订单', '新增订单', '支付订单'])
        self.state.review_count += 1
        print('[load_source_data] 节点执行完毕后的状态')

    # 通过and_
    @listen(and_(load_source_data))
    def generate_draft(self):
        print("[generate_draft] 生成草稿")
        if self.state.draft_content=='':
            self.state.draft_content = self.state.raw_text + " ——经过模型润色后的草稿"
        print('[generate_draft]节点执行完毕后的状态')

    @listen(generate_draft)
    def after_draft(self):
        print("[after_draft] 执行节点")
        # 随机生产1-10之间的整数，如果是偶数时，则抛出异常
        rn = randint(1,10)
        if rn % 2 == 0:
            raise RuntimeError(f"after_draft 任务执行失败: {rn}")
        print('[after_draft]节点执行完毕后的状态')

    @listen(after_draft)
    def finish_work(self):
        print(f"[finish_work]")

if __name__ == "__main__":
    flow1 = DemoWorkFlow()
    state_id = None or "1062fb31-685f-470b-87c1-ca92dbf3fefd"
    try:
        flow1.kickoff(restore_from_state_id=state_id)
        print("最终状态： ", flow1.state)
    except Exception as e:
        print("执行工作流出现了异常:", e)
