# 🎓 University AI Assistant using RAG

## 📌 Project Overview

The University AI Assistant is a locally running AI-powered application that answers student questions using information from university curriculum documents.

It uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information from PDF documents and generate answers using a locally hosted open-source Large Language Model (LLM).

The system is designed to provide document-based answers with source page references while reducing the chances of AI hallucinations.

## 🎯 Objectives

- Build a local AI-powered university assistant.
- Extract information from university PDF documents.
- Retrieve relevant content using semantic search.
- Generate answers using an open-source LLM.
- Display source page references.
- Evaluate answer quality, response time and memory usage.

## ⚙️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Streamlit | User interface |
| PyMuPDF | PDF text extraction |
| Sentence Transformers | Text embeddings |
| FAISS | Vector database and similarity search |
| GPT4All | Local LLM execution |
| Qwen2.5-1.5B-Instruct | Answer generation |
| Pandas / CSV | Evaluation results |
| Psutil | RAM monitoring |

## 🏗️ System Architecture

1. **PDF Extraction:** Extract text from the AICTE curriculum PDF.
2. **Text Chunking:** Split extracted text into smaller chunks and preserve page numbers.
3. **Embedding Generation:** Convert text chunks into numerical vectors using Sentence Transformers.
4. **Vector Database:** Store embeddings in FAISS.
5. **Retrieval:** Retrieve the three most relevant chunks for a student query.
6. **Answer Generation:** Pass retrieved context to the local Qwen 1.5B model.
7. **Response:** Generate an answer with source page references.

## 📂 Project Structure

```text
university_ai_assistant/
│
├── data/
│   └── CS (AIDS).pdf
│
├── app.py
├── extract_pdf.py
├── chunk_text.py
├── create_embeddings.py
├── create_vector_db.py
├── retrieve.py
├── rag_pipeline.py
├── evaluate_rag.py
├── test_questions.py
├── test_model.py
├── check_chunks.py
├── inspect_chunks.py
├── evaluation_results.csv
├── .gitignore
└── README.md
```

## 💻 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/AkshayaTarumani/university-ai-assistant.git
cd university-ai-assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install streamlit pymupdf sentence-transformers faiss-cpu gpt4all numpy pandas psutil openpyxl
```

### 4. Download the local LLM

Download the Qwen2.5-1.5B-Instruct-Q4_K_M GGUF model and place it in a local folder.

Update the `model_path` in `rag_pipeline.py` and `app.py` to match your model location.

### 5. Prepare the RAG database

Run these scripts in order:

```bash
python extract_pdf.py
python chunk_text.py
python create_embeddings.py
python create_vector_db.py
```

### 6. Run the application

```bash
streamlit run app.py
```

## 📊 Evaluation

The project includes 25 test questions:

- 10 Easy questions
- 10 Hard questions
- 5 Unanswerable questions

The evaluation script records generated answers, source pages, response time and RAM usage in a CSV file.

Run evaluation using:

```bash
python evaluate_rag.py
```

## 🔒 Key Features

- Fully local LLM inference.
- Document-based question answering.
- Semantic search using FAISS.
- Page-level source references.
- Hallucination-aware prompting.
- Automated evaluation framework.
- No paid cloud AI APIs required.

## 📚 Dataset

**AICTE Model Curriculum 2021**

Bachelor of Technology in Computer Science and Engineering (Artificial Intelligence and Data Science).

The PDF is included in the `data` folder.

## 🚀 Future Enhancements

- Support multiple university documents.
- Improve retrieval accuracy using reranking.
- Add conversational memory.
- Add university comparison and recommendation features.
- Improve evaluation using automated answer-quality metrics.

## 👩‍💻 Author

**Akshaya Tarumani**

GitHub: https://github.com/AkshayaTarumani

---

*This project was developed as a local AI and Machine Learning application using Retrieval-Augmented Generation.*
