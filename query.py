import pickle
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

def load_data():
    with open("data.pkl", "rb") as f:
        return pickle.load(f)

def search(query, top_k=3):
    chunks, embeddings = load_data()
    query_embedding = model.encode([query])[0]

    scores = np.dot(embeddings, query_embedding)
    top_indices = np.argsort(scores)[-top_k:][::-1]

    return [chunks[i] for i in top_indices]