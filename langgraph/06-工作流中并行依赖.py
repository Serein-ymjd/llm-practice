from pydantic import BaseModel
from crewai.flow.flow import start, listen, and_
from crewai import Flow


class WorkFlowState(BaseModel):
    raw_text: str = ""
    draft_content: str = ""
    review_count: int = 2


class DemoWorkFlow(Flow[WorkFlowState]):
    # 两个节点并行开始
    @start()
    def load_source_data(self):
        print("[load_source_data] 加载原始数据")
        self.state.raw_text = "大模型工作流的示例文本内容"
        print('[load_source_data]节点执行完毕后的状态')


    @start()
    def init_counter(self):
        print("[init_counter] 初始化计数器")
        self.state.review_count = 2
        print('[init_counter]节点执行完毕后的状态')


    # 通过and_
    @listen(and_(load_source_data, init_counter))
    def generate_draft(self):
        print("[generate_draft] 生成草稿")
        self.state.draft_content = self.state.raw_text + " ——经过模型润色后的草稿"
        print('[generate_draft]节点执行完毕后的状态',self.state)

    @listen(generate_draft)
    def after_draft(self):
        print("[after_draft] 执行节点")
        self.state.review_count += 1
        print('[after_draft]节点执行完毕后的状态',self.state)

    @listen(after_draft)
    def finish_work(self):
        print(f"[finish_work] 流程结束的状态={self.state}")


if __name__ == "__main__":
    flow1 = DemoWorkFlow()
    flow1.kickoff()
    print(f"\nstate_id = {flow1.state.id}")
    print(f"flow1.state={flow1.state}")