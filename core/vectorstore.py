import chromadb
from chromadb.config import Settings
from core.config import CHROMA_DB_DIR

client = chromadb.Client(
    Settings(persist_directory=CHROMA_DB_DIR)
)

collection = client.get_or_create_collection(name="documents")

def add_to_vectorstore(chunks, embedding_function):
    print(f"🔄 Preparing to add {len(chunks)} chunks to vectorstore...", flush=True)
    
    documents = []
    embeddings = []
    metadatas = []
    ids = []
    
    for i, chunk in enumerate(chunks):
        embedding = embedding_function(chunk["content"])
        documents.append(chunk["content"])
        embeddings.append(embedding)
        metadatas.append({"source": chunk["source"]})
        ids.append(f"id_{i}")
        
        if (i + 1) % 10 == 0:
            print(f"⏳ Processed {i + 1}/{len(chunks)} chunks...", flush=True)

    print("📤 Uploading batch to ChromaDB...", flush=True)
    collection.add(
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas,
        ids=ids
    )
    print("✅ Batch upload complete.", flush=True)


def query_vectorstore(query_embedding, top_k=4):
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )
    return results


def count_documents():
    return collection.count()


def is_empty():
    return count_documents() == 0