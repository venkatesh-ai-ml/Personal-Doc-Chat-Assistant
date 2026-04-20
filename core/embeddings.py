from openai import OpenAI
from core.config import OPENAI_API_KEY, EMBEDDING_MODEL, OPENAI_API_BASE

client = OpenAI(api_key=OPENAI_API_KEY, base_url=OPENAI_API_BASE)

def get_embedding(text):
    response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=text
    )
    return response.data[0].embedding