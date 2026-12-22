from langchain_mcp_adapters.client import MultiServerMCPClient,StreamableHttpConnection
import asyncio
from langgraph.prebuilt import create_react_agent
from models import get_lc_qwen_llm_client

llm = get_lc_qwen_llm_client("qwen4-max")

connection_configs = {
    "my_langflow_mcp": {  # 名称随意命名
        "url": "http://<internal-host>/api/v1/mcp/project/2668316f-8df0-4ac2-b49a-12632b02644c/streamable",
        "transport": "streamable_http",
        "headers": {
            "x-api-key": os.getenv("LANGFLOW_API_KEY", "")
        }
    }
}

my = StreamableHttpConnection(transport="streamable_http",
                         url="http://<internal-host>/api/v1/mcp/project/2668316f-8df0-4ac2-b49a-12632b02644c/streamable",
                         headers={
            "x-api-key": os.getenv("LANGFLOW_API_KEY", "")
        })

async def main(q,server_name:str="my_config"):
    client = MultiServerMCPClient({"my_config":my})
    tools = await client.get_tools(server_name="my_config")

    for tool in tools:
        print(tool.name,tool.description)

    print("---------mcp的工具获取之后,配置agent中---------------")
    agent = create_react_agent(llm,tools)
    resp = await agent.ainvoke({"messages":[{"role":"user","content":q}]})

    print("应答内容:",resp['messages'][-1].content)

if __name__ == '__main__':
    asyncio.run(main("请写一个关于爱情的笑话"))