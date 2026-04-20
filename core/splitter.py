from core.config import CHUNK_SIZE, CHUNK_OVERLAP

def split_text(text):
    chunks = []
    start = 0

    while start < len(text):
        end = start + CHUNK_SIZE
        chunk = text[start:end]
        chunks.append(chunk)
        start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks


def split_documents(documents):
    all_chunks = []

    for doc in documents:
        chunks = split_text(doc["content"])
        for chunk in chunks:
            all_chunks.append({
                "content": chunk,
                "source": doc["source"]
            })

    return all_chunks