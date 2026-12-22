from langchain.agents import create_react_agent
from mcp import StdioServerParameters,ClientSession
from mcp.client.stdio import stdio_client
import asyncio
from models import get_lc_qwen_llm_client

llm = get_lc_qwen_llm_client("qwen4-max")

params = StdioServerParameters(command="python",args=["02-mcp_server_stdio.py"])

async def main(user_input:str=""):
    # 基于stdio参数，创建客户端的输入输出流
    async with stdio_client(params) as (reader, writer):
        # 基于输入输出流，创建会话
        async with ClientSession(reader, writer) as session:
            await session.initialize()  # 协程，初始化会话

            print("---获取所有可用的工具信息---")
            tools = await session.list_tools()
            mt_tools = []
            for tool in tools.tools:
                print(tool.name, tool.description)
                # print("--正在执行--")
                # result = await session.call_tool(tool.name,arguments={"a":a,"b":b})
                # print("结果:",result.content[0].text)
            agent = create_react_agent(llm, tools.tools)
            result = await agent.ainvoke({"messages": [{"role": "user", "content": user_input}]})

            print(result['messages'][-1].content)

if __name__ == '__main__':
    asyncio.run(main("2和3相加的结果是多少"))

