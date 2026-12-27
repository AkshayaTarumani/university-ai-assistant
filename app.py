
import streamlit as st
import faiss
import pickle
import numpy as np

from sentence_transformers import SentenceTransformer
from gpt4all import GPT4All


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="University AI Assistant",
    page_icon="🎓",
    layout="wide"
)


# ---------------- LOAD MODELS ----------------

@st.cache_resource
def load_resources():

    embedding_model = SentenceTransformer(
        "all-MiniLM-L6-v2"
    )

    index = faiss.read_index(
        "data/university.index"
    )

    with open("data/chunks_metadata.pkl", "rb") as file:
        chunks = pickle.load(file)

    llm = GPT4All(
        model_name="Qwen2.5-1.5B-Instruct-Q4_K_M.gguf",
        model_path=r"C:\Users\Akshya\Downloads",
        allow_download=False,
        device="cpu"
    )

    return embedding_model, index, chunks, llm


# ---------------- RAG FUNCTION ----------------

def get_answer(question, embedding_model, index, chunks, llm):

    query_embedding = embedding_model.encode([question])

    query_embedding = np.array(
        query_embedding
    ).astype("float32")

    distances, indices = index.search(
        query_embedding, 3
    )

    context = ""
    sources = []

    for idx in indices[0]:

        if idx == -1:
            continue

        chunk = chunks[idx]

        context += (
            f"\nPage {chunk['page']}:\n"
            f"{chunk['text']}\n"
        )

        sources.append({
            "page": chunk["page"],
            "text": chunk["text"]
        })

    prompt = f"""
You are a helpful University AI Assistant.

Answer the question using ONLY the document context.

Rules:
1. Do not invent facts.
2. If the answer is unavailable, say:
   "The information is not available in the document."
3. Mention the relevant PDF page number in your answer.
4. Give a clear and student-friendly explanation.

DOCUMENT CONTEXT:
{context}

STUDENT QUESTION:
{question}

ANSWER:
"""

    response = llm.generate(
        prompt,
        max_tokens=300,
        temp=0.2
    )

    return response, sources


# ---------------- UI DESIGN ----------------

st.title("🎓 University AI Assistant")

st.write(
    "Ask questions about your university curriculum "
    "and get answers directly from the official document."
)

st.divider()

# Sidebar
with st.sidebar:

    st.title("📚 About")

    st.write(
        "This assistant uses Retrieval-Augmented Generation "
        "(RAG) to answer questions from the AICTE "
        "AI and Data Science curriculum."
    )

    st.divider()

    st.subheader("Technology Stack")

    st.write("• Python")
    st.write("• Streamlit")
    st.write("• FAISS")
    st.write("• Sentence Transformers")
    st.write("• Qwen 1.5B")

    st.divider()

    st.caption("Document: AICTE Model Curriculum 2021")

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()


# ---------------- CHAT HISTORY ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant" and "sources" in message:

            with st.expander("📄 View Source Pages"):

                for source in message["sources"]:

                    st.markdown(
                        f"**Page {source['page']}**"
                    )

                    st.write(source["text"][:700])


# ---------------- USER INPUT ----------------

question = st.chat_input(
    "Ask something about your university curriculum..."
)

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching document and generating answer..."):

            try:

                embedding_model, index, chunks, llm = load_resources()

                answer, sources = get_answer(
                    question,
                    embedding_model,
                    index,
                    chunks,
                    llm
                )

                st.markdown(answer)

                with st.expander("📄 View Source Pages"):

                    for source in sources:

                        st.markdown(
                            f"**Page {source['page']}**"
                        )

                        st.write(source["text"][:700])

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as e:

                st.error(f"Something went wrong: {e}")
