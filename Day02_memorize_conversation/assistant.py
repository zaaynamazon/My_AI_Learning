from openai import OpenAI
from dotenv import load_dotenv
import os
load_dotenv()

## sundarikaram
print("=" * 40) 
print("      My AI Assistant")
print("=" * 40) 
messages=[]

# create a client instance
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)  

print("Hello! I am an AI assistant. You can ask me anything. Type 'exit' or 'quit' to end the conversation.")
while True:
    user_input = input("You: ")
    
    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break
    messages.append({"role": "user", "content": user_input})
    response = client.chat.completions.create(
        model=os.getenv("MODEL_GEMMA"),
        messages=messages
    )
    model_response = response.choices[0].message.content    
    messages.append({"role": "assistant", "content": model_response})
    print("AI:", model_response)
    
    
    print("=" * 40) 
    print("              Conversation History:")

    for message in messages:
        print(f"{message['role'].capitalize()}: {message['content']}")
    print("=" * 40) 
        
