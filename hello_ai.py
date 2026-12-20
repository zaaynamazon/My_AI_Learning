from openai import OpenAI
from dotenv import load_dotenv
import os
load_dotenv()

print(os.getenv("BASE_URL"))
print(os.getenv("API_KEY"))
print(os.getenv("MODEL"))   

# create a client instance
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)   

response = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[
        {"role": "user", "content": "Who is current president of USA."}
    ]
)
print(response.choices[0].message.content)
    