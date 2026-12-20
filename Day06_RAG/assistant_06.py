from openai import OpenAI
from dotenv import load_dotenv
import os
import numpy as np

from retriever import load_documents
load_dotenv()

''' below is the plan
Generate an embedding
Compare it with the question embedding
calculate the similarity score
remember the highest score
return the best match document'''

input_text = "The weather is pleasant today, with clear skies and a gentle breeze throughout the day. Heavy rainfall is expected in the evening, so people should carry umbrellas when going outside. During summer, temperatures can rise significantly, making it important to stay hydrated and avoid direct sunlight."
## generate an embedding
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)  

def embedding_text(text):
    # This function generates an embedding for the given text
    # You can use a pre-trained model or an API to generate embeddings
    # For example, using OpenAI's API:
    import openai
    response = client.embeddings.create(
        input=text,
        model=os.getenv("MODEL_EMBED")
    )
    return response.data[0].embedding

## generate embedding for the documents stored under Knowledge folder and store them in a dictionary with the document name as the key and the embedding vector as the value. This can be done using the load_documents() function from retriever.py and then calling the embeddings.create() method for each document content. 
## pull all the documents from the knowledge folder and store them in a dictionary with the document name as the key and the document content as the value. This can be done using the load_documents() function from retriever.py.

def top_search_documents(input_text, top_n=1):
    document_embeddings = {}
    for document_name, document_content in load_documents().items():
        document_embeddings[document_name] = embedding_text(document_content)   
    
    ## I want to print the document names and their corresponding embedding vectors to verify that the embeddings have been generated correctly. This can be done by iterating over the document_embeddings dictionary and printing the document name and its corresponding embedding vector.
    print("Document embeddings:")   
    for document_name, embedding in document_embeddings.items():
        print(f"{document_name}: {embedding}")
        
    ## now do a comparison of the input text embedding with the document embeddings and calculate the cosine similarity score for each document with the input text using cosine similarity. This can be done using the embeddings.similarity() method for each document embedding vector and the input text embedding vector. Finally, return the top N documents as the most relevant documents for the given query. 
    similarity_scores = {}  
    for document_name, document_embedding in document_embeddings.items():
        similarity_score = np.dot(embedding_text(input_text), document_embedding) / (np.linalg.norm(embedding_text(input_text)) * np.linalg.norm(document_embedding))
        similarity_scores[document_name] = similarity_score 
        print(f"Similarity score for {document_name}: {similarity_score}")
        
    ## list down the documents based on the similarity score and return the top N documents as the most relevant documents for the given query. This can be done using the sorted() function and then slicing the list to get the top N documents. Finally, return the top N documents as the most relevant documents for the given query.
    top_n_documents = sorted(similarity_scores.items(), key=lambda x: x[1], reverse=True)[:top_n]
    
    return top_n_documents
document_embeddings = {}
for document_name, document_content in load_documents().items():
    document_embeddings[document_name] = embedding_text(document_content)   
    
## I want to print the document names and their corresponding embedding vectors to verify that the embeddings have been generated correctly. This can be done by iterating over the document_embeddings dictionary and printing the document name and its corresponding embedding vector.
print("Document embeddings:")   
for document_name, embedding in document_embeddings.items():
    print(f"{document_name}: {embedding}")
    
## now do a comparison of the input text embedding with the document embeddings and calculate the cosine similarity score for each document with the input text using cosine similarity. This can be done using the embeddings.similarity() method for each document embedding vector and the input text embedding vector. Finally, return the top N documents as the most relevant documents for the given query. 
similarity_scores = {}  
for document_name, document_embedding in document_embeddings.items():
    similarity_score = np.dot(embedding_text(input_text), document_embedding) / (np.linalg.norm(embedding_text(input_text)) * np.linalg.norm(document_embedding))
    similarity_scores[document_name] = similarity_score 
    print(f"Similarity score for {document_name}: {similarity_score}")
    
## list down the documents based on the similarity score and return the top N documents as the most relevant documents for the given query. This can be done using the sorted() function and then slicing the list to get the top N documents. Finally, return the top N documents as the most relevant documents for the given query.
top_n = 1  
for document_name, similarity_score in sorted(similarity_scores.items(), key=lambda x: x[1], reverse=True)[:top_n]:
    print(f"{document_name} with similarity score: {similarity_score}")    




