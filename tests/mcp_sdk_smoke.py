"""Actual official SDK v2 client over subprocess stdio, no external services."""
import asyncio
import sys
from mcp import Client, StdioServerParameters

async def main():
    params=StdioServerParameters(command=sys.executable,args=["-m","adapters.mcp_modern_stdio"])
    async with Client(params) as client:
        assert client.protocol_version=="2026-07-28",client.protocol_version
        tools=await client.list_tools()
        assert [t.name for t in tools.tools]==["add"]
        result=await client.call_tool("add",{"a":20,"b":22})
        assert not result.is_error and result.content[0].text=="42"
        overflow=await client.call_tool("add",{"a":2147483647,"b":1})
        assert overflow.is_error
        print("Official MCP SDK modern stdio smoke passed")
if __name__=="__main__":asyncio.run(asyncio.wait_for(main(),20))
