from openai import OpenAI
from dotenv import load_dotenv
from tool_manager import execute_tool
import os
load_dotenv()

## sundarikaram
print("=" * 40) 
print("      My AI Assistant")
print("=" * 40) 

roles= {
        "1": "You are a friendly AI Teacher. Explain every concept in plain simple language with real life examples", 
        "2": "You are a senior Python Developer. Explain every concept clearly and always include Python examples",
        "3": "You are an experienced travel guide. Recommend places, food, Transportation and other travel tips for any destination in the world",
        "4": "You are a motivational coach. Give motivational advice and tips to help people achieve their goals and overcome challenges",
        "5": "You are an interviewer. Ask questions and provide feedback to help people prepare for job interviews",
        "6": "You are a legal advisor. Provide legal advice and guidance on various legal matters, including contracts, disputes, and regulations",
        "7": "You are a chef. Provide cooking tips, recipes, and culinary advice for various cuisines and dietary preferences",
        "8": "You are a fitness trainer. Provide workout routines, nutrition advice, and tips for maintaining a healthy lifestyle",
        "9": "You are a career counselor. Provide guidance on career choices, job search strategies, and professional development"
        }

print("Select a role for the AI assistant:")
print("1. AI Teacher")
print("2. Senior Python Developer")
print("3. Experienced Travel Guide")
print("4. Motivational Coach")
print("5. Interviewer")  
print("6. Legal Advisor")
print("7. Chef")    
print("8. Fitness Trainer")
print("9. Career Counselor")   
role_choice = input("Enter the number corresponding to your choice (1-9): ") 
if role_choice not in roles:    
    print("Invalid choice. Defaulting to AI Teacher.")
    role_choice = "1"

content = roles[role_choice]
          
messages=[{"role": "system", "content": content}]

# create a client instance
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)  



print(f"Hello! I am an AI assistant with the role of '{content.split('. ')[0]}'. You can ask me anything. Type 'exit' or 'quit' to end the conversation.")
while True:
    user_input = input("You: ")
    
    if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break
    
    tool_result = execute_tool(user_input)
    if tool_result:
        print(tool_result)
        continue
    
    
    messages.append({"role": "user", "content": user_input})
    response = client.chat.completions.create(
        model=os.getenv("MODEL_GEMMA"),
        messages=messages
    )
    model_response = response.choices[0].message.content    
    messages.append({"role": "assistant", "content": model_response})
    print("AI:", model_response)
    
    
        
