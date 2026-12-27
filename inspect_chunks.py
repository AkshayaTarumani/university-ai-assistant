import pickle

with open("data/chunks_metadata.pkl", "rb") as file:
    chunks = pickle.load(file)

print("Checking the chunks returned by retrieval...")

# Inspect the pages that appeared in your previous search
for page in [12, 102, 124]:
    print(f"\n========== PAGE {page} ==========")

    for chunk in chunks:
        if chunk["page"] == page:
            print("Text length:", len(chunk["text"]))
            print(chunk["text"][:1000])

# Find the 8 largest chunks
print("\n========== LARGEST CHUNKS ==========")

largest = sorted(
    chunks,
    key=lambda x: len(x["text"]),
    reverse=True
)[:8]

for chunk in largest:
    print("\nPage:", chunk["page"])
    print("Text length:", len(chunk["text"]))
    print(chunk["text"][:700])
    print("-" * 50)