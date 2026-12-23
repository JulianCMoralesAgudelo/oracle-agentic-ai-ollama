import asyncio
import os
from langchain_mcp_adapters.client import MultiServerMCPClient

async def main():
    server_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mcp_math_server.py")
    client = MultiServerMCPClient({"math": {"command": "python", "args": [server_path], "transport": "stdio"}})
    tools = await client.get_tools()
    print(f"Herramientas MCP descubiertas: {len(tools)}")
    for tool in tools:
        print(f"- {tool.name}: {tool.description}")

asyncio.run(main())
