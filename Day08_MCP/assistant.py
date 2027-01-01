"""
get the userinput from the user and return it as a string.

call the server function to get the list of tools with descriptions and return it as a list of strings.


"""
import asyncio
from mcp_client import connect, disconnect, discover_tools, execute_tool
from model_usage import choose_tool, model_nl_response 
async def get_tools_list():
    tools_list = []
    try:
        client = await connect()

        async with client:
            tools = await client.list_tools()
            for tool in tools:
                tools_list.append(tool)
    except Exception as e:
        print(f"Error occurred: {e}")
    finally:
        if client:
            await disconnect(client)
    return tools_list


## Now use the tool_name to call the execute_tool function and pass the user input as arguments to the tool and get the response from the tool and return it as a string.
async def tool_execution(tool_name, arguments=None):
    result = None
    client = None

    try:
        client = await connect()

        async with client:
            result = await execute_tool(
                client,
                tool_name,
                arguments
            )

            print(f"Result from tool {tool_name}: {result}")

    except Exception as e:
        print(f"Error occurred: {e}")

    finally:
        if client:
            await disconnect(client)

    return result

user_input = input("Please enter your input: ")
tools_list = asyncio.run(get_tools_list())
for tool in tools_list:
    print(f"Tool Name: {tool.name}, Description: {tool.description}")
    

    
## call the ollama planner with the user input and tools list and get the response with the appropriate tool to use and the arguments to pass to the tool and return the response as a string.
chosen_tool = choose_tool(user_input, tools_list)
print("chosen_tool value:", repr(chosen_tool))
print("chosen_tool type:", type(chosen_tool))

print(chosen_tool)
import json

chosen_tool = chosen_tool.strip()

# Remove Markdown code block formatting
if chosen_tool.startswith("```json"):
    chosen_tool = chosen_tool[7:]

if chosen_tool.endswith("```"):
    chosen_tool = chosen_tool[:-3]

chosen_tool = chosen_tool.strip()

chosen_tool = json.loads(chosen_tool)

tool_name = chosen_tool["tool"]
arguments = chosen_tool["arguments"]

print(f"Tool Name: {tool_name}, Arguments: {arguments}")
result = asyncio.run(tool_execution(tool_name, arguments=arguments))

print(f"Result from tool {tool_name}: {result.content[0].text}")

## write this in a better english and natural language. call Ollama Model 

model_nl_response = model_nl_response(user_input, result)

print(f"AI Response: {model_nl_response}")
