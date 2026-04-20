from openai import OpenAI
from core.config import OPENAI_API_KEY, LLM_MODEL
from core.loader import load_documents

client = OpenAI(api_key=OPENAI_API_KEY)

def summarize_documents():
    documents = load_documents()
    full_text = "\n\n".join([doc["content"] for doc in documents])

    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": "Summarize the following documents clearly and concisely."},
            {"role": "user", "content": full_text[:12000]}  # Prevent token overflow
        ]
    )

    return response.choices[0].message.content