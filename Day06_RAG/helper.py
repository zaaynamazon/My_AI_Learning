from openai import OpenAI
from dotenv import load_dotenv
import os
import numpy as np

load_dotenv()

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

def load_documents():
    # This function loads the documents from the knowledge folder and returns a dictionary with the document name as the key and the document content as the value.
    knowledge_folder = "knowledge"
    documents = {}
    for filename in os.listdir(knowledge_folder):
        if filename.endswith(".txt"):
            with open(os.path.join(knowledge_folder, filename), "r") as f:
                documents[filename] = f.read()
    return documents

def generate_document_embeddings():
    # This function generates embeddings for each document and returns a dictionary with the document name as the key and the embedding vector as the value.
    documents = load_documents()
    embeddings = {}
    for filename, content in documents.items():
        embeddings[filename] = embedding_text(content)
    return embeddings

def cosine_similarity(vec1, vec2):
    # This function calculates the cosine similarity between two vectors.
    return np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))

def read_file(file_path):
    # This function reads the content of a file and returns it as a string.
    try:
        with open(file_path, "r") as f:
            return f.read()
    except FileNotFoundError:
        return "File not found: " + file_path
    except Exception as e:
        return "Error reading file: " + str(e)