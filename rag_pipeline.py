
import faiss
import pickle
import numpy as np

from sentence_transformers import SentenceTransformer
from gpt4all import GPT4All


def load_resources():

    print("Loading embedding model...")
    embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

    print("Loading FAISS database...")
    index = faiss.read_index("data/university.index")

    with open("data/chunks_metadata.pkl", "rb") as file:
        chunks = pickle.load(file)

    print("Loading Qwen 1.5B model...")

    llm = GPT4All(
        model_name="Qwen2.5-1.5B-Instruct-Q4_K_M.gguf",
        model_path=r"C:\Users\Akshya\Downloads",
        allow_download=False,
        device="cpu"
    )

    print("University Assistant is ready!")

    return embedding_model, index, chunks, llm


def get_answer(question, embedding_model, index, chunks, llm):

    query_embedding = embedding_model.encode([question])
    query_embedding = np.array(query_embedding).astype("float32")

    distances, indices = index.search(query_embedding, 3)

    retrieved_text = ""
    source_pages = []

    for idx in indices[0]:

        if idx == -1:
            continue

        chunk = chunks[idx]

        retrieved_text += (
            f"\nPage {chunk['page']}:\n"
            f"{chunk['text']}\n"
        )

        source_pages.append(chunk["page"])

    source_pages = sorted(set(source_pages))

    prompt = f"""
You are a University Assistant.

Answer the student's question using ONLY the
provided university document context.

If the answer is not available in the context,
say: "The information is not available in the document."

Do not invent information.

Document Context:
{retrieved_text}

Student Question:
{question}

Answer:
"""

    response = llm.generate(
        prompt,
        max_tokens=300,
        temp=0.2
    )

    return response, source_pages

