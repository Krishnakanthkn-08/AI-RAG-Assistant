# index.py
import chromadb
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os

#  Force a persistent DB folder named "tvs_chroma_db" 
chroma_client = chromadb.PersistentClient(path="tvs_chroma_db")

# Create or get collection
try:
    collection = chroma_client.get_collection("tvs_data")
except Exception:
    collection = chroma_client.create_collection("tvs_data")

# Load docs and chunking 
docs_folder = "TVS_DOCS"
documents = []
for file in os.listdir(docs_folder):
    if file.endswith(".txt"):
        with open(os.path.join(docs_folder, file), "r", encoding="utf8") as f:
            documents.append({"text": f.read(), "source": file})

splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=50)
chunks = []
for doc in documents:
    parts = splitter.split_text(doc["text"])
    for part in parts:
        chunks.append({"text": part, "source": doc["source"]})

# Insert (clear existing if you want to rebuild fresh)
# collection.delete()  
for i, chunk in enumerate(chunks):
    collection.add(
        ids=[str(i)],
        documents=[chunk["text"]],
        metadatas=[{"source": chunk["source"]}]
    )

print("✅ Vector database built successfully!")
print("Total Chunks:", len(chunks))
