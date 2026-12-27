
import pickle

with open("data/chunks_metadata.pkl", "rb") as file:
    chunks = pickle.load(file)

print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    if i < 10:
        print("\nChunk:", i + 1)
        print("Page:", chunk["page"])
        print("Text length:", len(chunk["text"]))
        print("Content:")
        print(chunk["text"][:500])
        print("-" * 50)
