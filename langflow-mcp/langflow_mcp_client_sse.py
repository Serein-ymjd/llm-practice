from langchain_mcp_adapters.client import MultiServerMCPClient,StreamableHttpConnection,SSEConnection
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

local_config=SSEConnection(transport="sse",
                         url="http://<internal-host>/sse")

async def main(q,server_name="my_config"):
    client=MultiServerMCPClient({"my_config":my,"local_config":local_config})
    tools= await client.get_tools(server_name=server_name)
    for tool in tools:
        print(tool.name,tool.description)
    agent=create_react_agent(llm,tools,prompt="把调用的工具名显示出来")
    resp= await agent.ainvoke({"messages":[{"role":"user","content":q}]})

    print("应答内容",resp['messages'][-1].content)
if __name__ == "__main__":
    asyncio.run(main("3乘5等于多少？","local_config"))
