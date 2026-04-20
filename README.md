# 🤖 DTS AI Assistant
An enterprise-grade **Retrieval-Augmented Generation (RAG)** application that enables users to interact with personal documents such as **PDF** and **DOCX** files through natural language conversations.  
The system combines semantic search, vector databases, and Large Language Models (LLMs) to deliver accurate, context-aware, and grounded responses.

---

## 🚀 Key Features
- 📄 Upload and chat with personal documents (PDF, DOCX)
- 🔍 Semantic search powered by embeddings
- 🧠 Context-aware answers using GPT models
- 🗂️ Vector storage and retrieval with ChromaDB
- 📝 Automatic document summarization
- 🏷️ Intelligent document tagging
- 🎤 Voice input support
- 🔊 Text-to-speech output
- 📤 Export chat history (TXT / Markdown)
- 📊 Retrieval evaluation metrics
- ✅ Unit testing with pytest
- ⚡ Clean and responsive UI
---
## 🧠 System Architecture

```text
User Uploads Document
        ↓
Document Parsing
        ↓
Text Chunking + Overlap
        ↓
Embedding Generation
        ↓
Vector Storage (ChromaDB)
        ↓
Top-K Semantic Retrieval
        ↓
LLM Context Injection
        ↓
Grounded Answer Generation
```

## 🛠️ Tech Stack
| Category | Technologies |
|---------|--------------|
| Language | Python |
| Frontend | Streamlit |
| AI Models | OpenAI GPT |
| Embeddings | text-embedding-3-small |
| Vector DB | ChromaDB |
| PDF Parsing | PyPDF2 |
| DOCX Parsing | python-docx |
| Testing | pytest |
---

## 📂 Project Structure
```bash
personal-doc-chat-assistant/
│── app.py
│── run.py
│── requirements.txt
│── .env
│── README.md
│
├── data/
│   └── vectorstore/
│
├── docs/
│   └── sample_files/
│
├── tests/
│   └── test_app.py
```
## ⚙️ Installation & Setup
### 1️⃣ Clone Repository
```bash
git clone https://github.com/your-username/personal-doc-chat-assistant.git
cd personal-doc-chat-assistant
```

### 2️⃣ Create Virtual Environment
```bash
python -m venv venv
```

### 3️⃣ Activate Environment
**Windows**
```bash
venv\Scripts\activate
```

**Mac/Linux**
```bash
source venv/bin/activate
```

### 4️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

## 🔑 Environment Variables
Create a `.env` file in the project root:

```ini
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4o-mini
EMBEDDING_MODEL=text-embedding-3-small
```

## ▶️ Run Application
```bash
python run.py
```

Open your browser:
```bash
http://localhost:5000
---

## 💬 Example Use Cases
- Ask questions from contracts, resumes, notes, reports
- Summarize long PDF documents instantly
- Search specific information from multiple files
- Build personal knowledge assistant
- Research document intelligence system
---

## 📊 Evaluation Metrics
The retrieval pipeline supports quality measurement using:
- Precision@K
- Hit Rate
- Retrieval Accuracy Tracking
- Search Performance Analysis
---

## 🧪 Testing
Run unit tests:
```bash
pytest
```

## 🛠️ Troubleshooting
### No Response in UI
Check terminal logs for:
- Missing API Key
- Model errors
- No indexed documents

### Reset Vector Database
```bash
delete data/vectorstore/*
python run.py
```

### Re-index Documents
Upload files again and restart application.
---

## 📌 Future Improvements

- Multi-user authentication
- Cloud deployment
- OCR for scanned PDFs
- Multi-language support
- Advanced analytics dashboard
- Citation-based answers
---

## 👨‍💻 Author
**Venkatesh**  
AI / ML Engineer
