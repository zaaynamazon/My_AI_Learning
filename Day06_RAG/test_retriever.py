import importlib.util
from retriever import load_documents, search_word_in_documents


documents = load_documents()
for document in documents:
    print(f"Document: {document}, Content: {documents[document]}")
    print("________________________________")
    
    
print("Searching for the word 'Python' in documents...")
print("________________________________")
search_text = input("Enter the text you want to search for in the documents: ")
results = search_word_in_documents(search_text, documents)
for document, content in results.items():
    print(f"Document: {document}, Content: {content}")
    print("________________________________")   
