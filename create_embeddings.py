
from sentence_transformers import SentenceTransformer
import pickle

# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Read chunks
chunks = []

with open("data/chunks.txt", "r", encoding="utf-8") as file:
    text = file.read()

import re

parts = re.split(r"--- CHUNK \d+ \| PAGE (\d+) ---", text)

for i in range(1, len(parts), 2):
    page_number = int(parts[i])
    chunk_text = parts[i + 1].strip()

    if chunk_text:
        chunks.append({
            "page": page_number,
            "text": chunk_text
        })

# Generate embeddings
texts = [chunk["text"] for chunk in chunks]

embeddings = model.encode(
    texts,
    show_progress_bar=True,
    convert_to_numpy=True
)

# Save embeddings and chunk metadata
with open("data/embeddings.pkl", "wb") as file:
    pickle.dump({
        "chunks": chunks,
        "embeddings": embeddings
    }, file)

print("Total embeddings:", len(embeddings))
print("Embedding dimensions:", embeddings.shape[1])
print("Embeddings saved successfully!")
