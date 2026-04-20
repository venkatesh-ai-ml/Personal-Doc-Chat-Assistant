from core.loader import load_documents
from core.splitter import split_documents
from core.vectorstore import add_to_vectorstore, is_empty
from core.retriever import retrieve
from core.llm import generate_answer
from core.embeddings import get_embedding

def process_documents():
    print("📂 Loading documents...", flush=True)
    documents = load_documents()
    print(f"📄 Loaded {len(documents)} documents.", flush=True)
    
    print("✂️ Splitting documents into chunks...", flush=True)
    chunks = split_documents(documents)
    print(f"🔗 Created {len(chunks)} chunks.", flush=True)
    
    print("🧠 Generating embeddings and adding to vectorstore (this may take a while)...", flush=True)
    add_to_vectorstore(chunks, get_embedding)
    print("✅ Vectorstore update complete.", flush=True)


def answer_question(query):
    if is_empty():
        print("⚠️ Vectorstore is empty, running ingestion before answering.", flush=True)
        process_documents()

    context_docs = retrieve(query)
    if not context_docs:
        return "No relevant documents found for this question. Please ensure your documents are loaded."

    answer = generate_answer(query, context_docs)
    return answer