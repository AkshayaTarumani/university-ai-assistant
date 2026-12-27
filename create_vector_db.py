
import pickle
import faiss
import numpy as np

# Load embeddings
with open("data/embeddings.pkl", "rb") as file:
    data = pickle.load(file)

embeddings = np.array(data["embeddings"]).astype("float32")

# Create FAISS index
dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

# Add embeddings
index.add(embeddings)

# Save FAISS index
faiss.write_index(index, "data/university.index")

print("FAISS database created successfully!")
print("Total vectors stored:", index.ntotal)
print("Vector dimensions:", dimension)

# Save chunk metadata separately
with open("data/chunks_metadata.pkl", "wb") as file:
    pickle.dump(data["chunks"], file)

print("Chunk metadata saved successfully!")
