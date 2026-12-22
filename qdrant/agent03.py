from langgraph.types import interrupt, Command
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.postgres import PostgresSaver
from typing import TypedDict
import random


class State(TypedDict):
    action_name: str


def plan_node(state: State):
    plan_action = random.choice(["删除本地所有文件", "读取a.txt文件", "删除库跑路。", "查询天气"])
    return {"action_name": plan_action}


def action_node(state: State):
    print("规则执行的任务: ", state['action_name'])
    if state['action_name'].find("删除") != -1:
        opt = interrupt("你确定要执行吗: yes/no ?")
        if opt == "yes":
            print("yes")
        else:
            print("no")
        return {"action_name": state['action_name'] + " 是否执行: " + opt}

    return {"action_name": state['action_name'] + " OK "}


sg = StateGraph(State)
sg.add_node("plan_node", plan_node)
sg.add_node("action_node", action_node)
sg.add_edge(START, "plan_node")
sg.add_edge("plan_node", "action_node")
sg.add_edge("action_node", END)

g = sg.compile()

if __name__ == '__main__':
    DB_URI = os.getenv("POSTGRES_URI", "")

    print("=== 正在连接 PostgreSQL 并初始化检查点 ===")
    with PostgresSaver.from_conn_string(DB_URI) as checkpointer:
        checkpointer.setup()

        # 注意这里：我们重新编译一个带 postgres 检查点的图，并起名为 g_with_pg
        g_with_pg = sg.compile(checkpointer=checkpointer)

        config = {"configurable": {"thread_id": "disen_007"}}

        print("=== 第 1 步：首次运行图（触发中断）===")
        # 注意：使用 g_with_pg.invoke 来执行
        result = g_with_pg.invoke({"action_name": "删除本地所有文件"}, config)
        print("暂停结果:", result)

        print("\n=== 第 2 步：恢复运行（模拟人工拒绝）===")
        # 注意：使用 g_with_pg.invoke 来恢复
        final_result = g_with_pg.invoke(Command(resume="no"), config)
        print("最终运行结果:", final_result)