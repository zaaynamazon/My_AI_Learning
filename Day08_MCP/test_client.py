import asyncio
from mcp_client import connect, disconnect, discover_tools, execute_tool


async def main():
    tools_list = []
    try:
        client = await connect()

        async with client:
            print("Successfully connected to MCP Server!")
            tools = await client.list_tools()
            print("\nAvailable MCP Tools:")
            

            for tool in tools:
                tools_list.append(tool)
                print(f"Tool Name: {tool.name}, Description: {tool.description}")
                
            return tools_list

    except Exception as e:
        print(f"Connection failed: {e}")
        return None
        
    finally:
        if client:
            await disconnect(client)
            print("Disconnected from MCP Server!")


if __name__ == "__main__":
    asyncio.run(main())
