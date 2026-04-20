import os
import sys
from dotenv import load_dotenv
from openai import OpenAI
import chromadb
from chromadb.config import Settings

# Add the current directory to sys.path to import core modules
sys.path.append(os.getcwd())

from core.config import OPENAI_API_KEY, OPENAI_API_BASE, EMBEDDING_MODEL, CHROMA_DB_DIR

def test_embeddings():
    print("Testing embeddings...")
    try:
        client = OpenAI(api_key=OPENAI_API_KEY, base_url=OPENAI_API_BASE)
        response = client.embeddings.create(
            model=EMBEDDING_MODEL,
            input="Hello, this is a test chunk."
        )
        print("✅ Embeddings working!")
        print(f"Embedding length: {len(response.data[0].embedding)}")
    except Exception as e:
        print(f"❌ Embeddings failed: {e}")

def test_chroma():
    print("Testing ChromaDB...")
    try:
        client = chromadb.Client(Settings(persist_directory=CHROMA_DB_DIR))
        collection = client.get_or_create_collection(name="test_collection")
        collection.add(
            documents=["test document"],
            embeddings=[[0.1] * 1536], # Typical size for text-embedding-3-small
            ids=["test_id"]
        )
        print("✅ ChromaDB working!")
    except Exception as e:
        print(f"❌ ChromaDB failed: {e}")

if __name__ == "__main__":
    test_embeddings()
    test_chroma()
