import pickle
import numpy as np
from sentence_transformers import SentenceTransformer

# Load model once (efficient)
model = SentenceTransformer('all-MiniLM-L6-v2')

def load_data():
    with open("models/data.pkl", "rb") as f:
        return pickle.load(f)

def search(query, top_k=3):
    chunks, embeddings = load_data()

    # Convert query to embedding
    query_embedding = model.encode([query])[0]

    # Compute similarity
    scores = np.dot(embeddings, query_embedding)

    # Get top results
    top_indices = np.argsort(scores)[-top_k:][::-1]

    return [chunks[i] for i in top_indices]

import ollama

def generate_answer(query, contexts):
    if not contexts:
        return "No relevant information found."

    context_text = "\n".join(contexts[:3])

    prompt = f"""
You are an AI assistant. Answer the question using ONLY the context below.

Context:
{context_text}

Question:
{query}

Instructions:
- Give a clear, human-like explanation
- Do NOT copy raw text
- Summarize and explain properly
"""

    response = ollama.chat(
        model="mistral",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]