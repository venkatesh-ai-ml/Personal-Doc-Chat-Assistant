from core.embeddings import get_embedding
from core.vectorstore import query_vectorstore, is_empty
from core.config import TOP_K

def retrieve(query):
    if is_empty():
        return []

    query_embedding = get_embedding(query)
    results = query_vectorstore(query_embedding, TOP_K)

    documents = []
    # Safely handle empty responses from Chroma
    docs_list = results.get("documents", [])
    if docs_list and len(docs_list) > 0:
        documents = docs_list[0] or []

    return documents