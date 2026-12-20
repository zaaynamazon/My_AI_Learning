from openai import OpenAI
from dotenv import load_dotenv
import os
import numpy as np
load_dotenv()
from retriever import load_documents, search_word_in_documents


client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)  

## Idea here is to get the input text and get the embedding vector for it. This embedding vector can be used to compare with other embedding vectors to find the similarity between them. This can be used to find the most relevant document for a given query.
## Get the embedding vector for all the documents in the knowledge folder and store them in a dictionary with the document name as the key and the embedding vector as the value. This can be done using the load_documents() function from retriever.py and then calling the embeddings.create() method for each document content.
## pull the cosine similarity score for each document with the input text
## then sort the documents based on the cosine similarity score and return the top N documents as the most relevant documents for the given query. This can be done using the search_word_in_documents() function from retriever.py and then calling the embeddings.create() method for each document content and then calculating the cosine similarity score between the input text embedding vector and each document embedding vector. Finally, sort the documents based on the cosine similarity score and return the top N documents as the most relevant documents for the given query.  

input_text = "The weather is pleasant today, with clear skies and a gentle breeze throughout the day. Heavy rainfall is expected in the evening, so people should carry umbrellas when going outside. During summer, temperatures can rise significantly, making it important to stay hydrated and avoid direct sunlight."

## get the emdedding score of the text


response = client.embeddings.create(
    model=os.getenv("MODEL_EMBED"),
    input= input_text
    )
 
 ## get the embedding vector from the response
embedding = response.data[0].embedding
print("Embedding vector## :", embedding)

## get the embedding for each document in the knowledge folder and store them in a dictionary with the document name as the key and the embedding vector as the value. This can be done using the load_documents() function from retriever.py and then calling the embeddings.create() method for each document content.

document_embeddings = {}    

load_documents = load_documents()
print("Documents loaded from knowledge folder:", load_documents )

## now convert these documents into embedding vectors and store them in a dictionary with the document name as the key and the embedding vector as the value. This can be done using the embeddings.create() method for each document content.

for document_name, document_content in load_documents.items():
    response = client.embeddings.create(
        model=os.getenv("MODEL_EMBED"),
        input= document_content
        )
    document_embeddings[document_name] = response.data[0].embedding         
    
print(list(document_embeddings.keys()))
def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# Now I need to pull the similarity score for each document with the input text using cosine similarity. This can be done using the embeddings.similarity() method for each document embedding vector and the input text embedding vector.  
similarity_scores = {}
for document_name, document_embedding in document_embeddings.items():
    similarity_Score = cosine_similarity(embedding, document_embedding)
    similarity_scores[document_name] = similarity_Score

## sort the documents based on the cosine similarity score and return the top N documents as the most relevant documents for the given query. This can be done using the sorted() function and then slicing the list to get the top N documents. Finally, return the top N documents as the most relevant documents for the given query.

sorted_documents = sorted(similarity_scores.items(), key=lambda x: x[1], reverse=True)
top_N_documents = sorted_documents[:3]
print("Top N documents based on cosine similarity score:", top_N_documents)