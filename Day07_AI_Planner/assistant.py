from tools import * 
from openai import OpenAI
from dotenv import load_dotenv
import os
from planner import choose_tool

load_dotenv()
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)  

## ask user to provide input

while True:
    user_request = input("What would you like to do? (Type 'exit' to quit): ")
    if user_request.lower() == 'exit':
        break

    tool_name = choose_tool(user_request)

    if tool_name == "get_current_time":
        result = get_current_time()
    elif tool_name == "roll_dice":
        result = roll_dice()
    elif tool_name == "generate_password":
        result = generate_password()
    else:
        result = "No tool required for this request."

    print(f"Result: {result}")
    ## call the AI model to generate a response based on the user input and the result from the tool    
    response = client.chat.completions.create(
        model=os.getenv("MODEL_GEMMA"),
        messages=[
            {
                "role": "user",
                "content": f"User Request: {user_request}\nTool Result: {result}"
            }
        ]
    )
    print(f"AI Response: {response.choices[0].message.content}")
    