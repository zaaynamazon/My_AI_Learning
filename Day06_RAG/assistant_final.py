''' Plan your work something like below:
a. create a function that takes input and gives the embedding
b. create a function that loads the documents from the knowledge folder and generates embeddings for each document and stores them in a dictionary with the document name as the key and the embedding vector as the value.
c. create a function that takes the input query and compares it with the document embeddings to find the document with the highest similarity score.
d. use the function to call the model and fetch answers from the documents based on the input query.
e. Use AI model to generate the answer based on the most relevant document and the input query.
f. return the answer to the user.'''

import os

from openai import OpenAI

from helper import embedding_text, load_documents, generate_document_embeddings, cosine_similarity, read_file

input_text =  input("Enter your query:")

input_embedding = embedding_text(input_text)
print(f"Input embedding: {input_embedding}")

document_embeddings = generate_document_embeddings()

for document_name, embedding in document_embeddings.items():
    print(f"{document_name}: {embedding}")
    
similarity_scores = {}
for document_name, document_embedding in document_embeddings.items():
    similarity_score = cosine_similarity(input_embedding, document_embedding)
    similarity_scores[document_name] = similarity_score
    print(f"Similarity score for {document_name}: {similarity_score}")
    
top_n = 1
top_n_documents = sorted(similarity_scores.items(), key=lambda x: x[1], reverse=True)[:top_n]
for document_name, similarity_score in top_n_documents:
    print(f"{document_name} with similarity score: {similarity_score}") 
    
## I want to continue ask questions to the model based on the most relevant document and the input query. This can be done by using the top_n_documents list to fetch the most relevant document and then using the input query to generate an answer from the model. Finally, return the answer to the user.   
## Everytime it should ask the user for input and based on input and query it should give me the answer

## Once the relevant document is identified, want to create the context for the model to generate the answer. 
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

document_name = top_n_documents[0][0]
## get the path of the document from the knowledge folder
document_path = os.path.join("knowledge", document_name)
document_content = read_file(document_path)

print(f"Hello! I am an AI assistant with the role of '{content.split('. ')[0]}'. You can ask me anything. Type 'exit' or 'quit' to end the conversation.")
while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break
    
    prompt= f"""
    You are given a document.
    Answer the question based on the document.
    If the answer is not present in the document, say "I don't know".
    document: {document_content}
    question: {user_input}        
    """
    messages.append({"role": "user", "content": prompt})
    
    response = client.chat.completions.create(
        model=os.getenv("MODEL_GEMMA"),
        messages=messages
    )
    model_response = response.choices[0].message.content
    messages.append({"role": "assistant", "content": model_response})
    print("AI:", model_response)
    