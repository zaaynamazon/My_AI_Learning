import asyncio
from mcp_client import connect, disconnect, discover_tools, execute_tool


async def main():
    try:
        client = await connect()

        async with client:
            print("Successfully connected to MCP Server!")
            tools = await client.list_tools()
            print("\nAvailable MCP Tools:")

            for tool in tools:
                print(tool.name)

    except Exception as e:
        print(f"Connection failed: {e}")


if __name__ == "__main__":
    asyncio.run(main())
