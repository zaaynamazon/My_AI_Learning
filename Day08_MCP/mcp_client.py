import sys
from pathlib import Path
import os
from xmlrpc import client
from fastmcp import Client
from fastmcp.client.transports import StdioTransport


async def connect():
    """
    Connect to the MCP Server over STDIO using the active Python interpreter.
    """
    server_path = os.path.join(
    os.path.dirname(__file__),
    "mcp_server.py"
    )

    client = Client(server_path)

    return client


async def disconnect(client):
    """
    Close the MCP connection.
    """
    await client.__aexit__(None, None, None)


async def discover_tools(client):
    """
    Retrieve all tools from the server.
    """
    tools = await client.list_tools()

    return tools


async def execute_tool(client, tool_name, arguments=None):
    """
    Execute a tool.
    """
    if arguments is None:
        arguments = {}

    result = await client.call_tool(tool_name, arguments)

    return result
