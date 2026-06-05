import asyncio

from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain_openai import ChatOpenAI
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langchain_core.messages import HumanMessage


llm = ChatOpenAI()

stdio_server_params = StdioServerParameters(
    command="python",
    args=["C:\\Projects\\Bogdan\\MCP\\basic-mcp\\servers\\math_server.py"],
)

async def main():
    print("Hello from basic-mcp!")
    async with stdio_client(stdio_server_params) as (read, write):
        async with ClientSession(read_stream=read, write_stream=write) as session:
            await session.initialize()
            print("session initialized")
            tools = await load_mcp_tools(session)
            print(tools)

            agent = create_agent(llm, tools=tools)
            result = await agent.ainvoke({"messages": [HumanMessage(content="What is 2+2?")]})
            print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
