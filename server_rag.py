# server_rag.py
from flask import Flask, request, jsonify
from flask_cors import CORS
import chromadb
from groq import Groq

app = Flask(__name__)
CORS(app)

# Use the same persistent path as index.py
chroma_client = chromadb.PersistentClient(path="tvs_chroma_db")

# Get the collection (create if missing so it never crashes)
try:
    collection = chroma_client.get_collection("tvs_data")
except Exception:
    collection = chroma_client.create_collection("tvs_data")

# Initialize GROQ
client = Groq(api_key="gskxxxxxxxxxxxxxxxxxxxxxx")

def rag_answer(query):
    results = collection.query(query_texts=[query], n_results=3)
    if not results["documents"]:
        return "Sorry, I couldn't find any information in TVS documents for that query."
    context = "\n\n".join(results["documents"][0])
    prompt = f"""You are an expert assistant for TVS Motor Company.
Answer using ONLY the context.

USER QUESTION:
{query}

CONTEXT:
{context}

ANSWER:
"""
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("text", "")
    reply = rag_answer(user_input)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    print("TVS RAG server running on http://127.0.0.1:5000/chat")
    app.run(port=5000)
