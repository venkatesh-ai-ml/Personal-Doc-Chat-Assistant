import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
# Default to OpenRouter if the key looks like one, or allow override
OPENAI_API_BASE = os.getenv("OPENAI_API_BASE", "https://openrouter.ai/api/v1" if OPENAI_API_KEY and OPENAI_API_KEY.startswith("sk-or-") else None)

EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")
LLM_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

CHROMA_DB_DIR = "data/vectorstore"
CHUNK_SIZE = 800
CHUNK_OVERLAP = 100
TOP_K = 4

if not OPENAI_API_KEY:
    raise EnvironmentError(
        "OPENAI_API_KEY is not set. Create a .env file with OPENAI_API_KEY=<your_key> and restart the app."
    )