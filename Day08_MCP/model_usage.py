""" 
purpose of this planner is to run the Ollama model with the user input and the tools list and 
get the response with the appropriate tool to use and the arguments to pass to the tool 
and return the response as a string.

"""

from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)  

''' Add code to call the AI Model
to pull the right tool from tools.py based on the user input and execute it.   '''



def choose_tool(user_request, tools_list):
    planner_prompt = f"""
    You are an AI planner.
    Available tools:
    {chr(10).join([f"{i+1}. {tool.name} - {tool.description}" for i, tool in enumerate(tools_list)])}
    If no tool is required, return:
    none
    Return ONLY the tool name.
    User Request:  {user_request}
    based on the user request also identify the arguments to pass to the tool and return it as a dictionary.
    """ 
    response = client.chat.completions.create(
        model=os.getenv("MODEL_GEMMA"),
        messages=[
        {
        "role":"user",
        "content":planner_prompt
        }])   
    print(f"I am here: Planner Prompt: {planner_prompt}")  
    return response.choices[0].message.content.strip()


def model_nl_response(user_request, result):
    response = client.chat.completions.create(
            model=os.getenv("MODEL_GEMMA"),
            messages=[
                {
                    "role": "user",
                    "content": f"User Request: {user_request}\nTool Result: {result}"
                }
            ]
        )
    return response.choices[0].message.content

