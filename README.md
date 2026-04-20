# 🤖 DTS AI Assistant

An AI-powered Retrieval-Augmented Generation (RAG) system that allows users to chat with their personal documents (PDF, DOCX) using natural language.

---

## 🚀 Features

- Semantic search using embeddings
- Vector database retrieval (ChromaDB)
- GPT-based contextual answering
- Automatic document summarization
- Smart document tagging
- Voice input & output
- Chat export (TXT / Markdown)
- Retrieval evaluation metrics (Precision@K, Hit Rate)
- Unit tests with pytest

---

## 🧠 Architecture

1. Document Loading
2. Text Chunking with Overlap
3. Embedding Generation
4. Vector Storage (ChromaDB)
5. Top-K Semantic Retrieval
6. LLM Context Injection
7. Grounded Answer Generation

---

## 🛠 Tech Stack

- Python
- Streamlit
- OpenAI API
- ChromaDB
- PyPDF2
- python-docx
- pytest

---

## 📊 Evaluation

- Precision@K
- Hit Rate
- Retrieval performance tracking

---

## ⚡ Installation

```bash
git clone <repo-url>
cd personal-doc-chat-assistant
pip install -r requirements.txt
```

---

## 👥 Team

1. Venkateshkumar M - AI/ML Engineer
2. Parthiban - AI/ML Fullstack Developer
3. Tamilharsan - DevOps Engineer

---

## 🧪 Chatbot troubleshooting

1. Create `.env` in project root:

```ini
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4o-mini
EMBEDDING_MODEL=text-embedding-3-small
```

2. Ingest documents and run server:

```bash
python run.py
```

3. Open browser at `http://localhost:5000` and ask a question.

4. If the UI shows no response, inspect your terminal for errors (missing key or `No documents are currently indexed`).

5. To reset embeddings, delete `data/vectorstore/*` and rerun `python run.py`.  