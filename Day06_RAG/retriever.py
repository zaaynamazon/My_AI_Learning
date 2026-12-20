from pathlib import Path
def load_documents():
    print("Loading documents from the 'Knowledge' folder...")
    documents = {}
    folder = Path("Knowledge")
    for file in folder.glob("*.txt"):
        documents[file.name] = file.read_text()
    print(f"Loaded {len(documents)} documents from the 'Knowledge' folder.")
    return documents

def search_word_in_documents(word, documents):
    results = {}
    for document, content in documents.items():
        if word.lower() in content.lower():
            results[document] = content
    return results