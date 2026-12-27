
import faiss
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load FAISS database
index = faiss.read_index("data/university.index")

# Load chunk metadata
with open("data/chunks_metadata.pkl", "rb") as file:
    chunks = pickle.load(file)

# Student question
query = input("Ask your university question: ")

# Convert question into embedding
query_embedding = model.encode([query])
query_embedding = np.array(query_embedding).astype("float32")

# Search FAISS
k = 3
distances, indices = index.search(query_embedding, k)

print("\nRelevant information:\n")

for i, idx in enumerate(indices[0]):
    if idx == -1:
        continue

    print(f"Result {i+1}")
    print("Page:", chunks[idx]["page"])
    print("Distance:", distances[0][i])
    print("Content:", chunks[idx]["text"])
    print("-" * 50)
