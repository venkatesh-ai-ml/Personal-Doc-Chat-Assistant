from openai import OpenAI
from core.config import OPENAI_API_KEY, LLM_MODEL
from core.loader import load_documents

client = OpenAI(api_key=OPENAI_API_KEY)

CATEGORIES = [
    "Research",
    "Finance",
    "Meeting Notes",
    "Personal",
    "Technical",
    "Recipes",
    "Healthcare"
]

def auto_tag_documents():
    documents = load_documents()
    tagged_results = []

    for doc in documents:
        response = client.chat.completions.create(
            model=LLM_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": f"Classify the document into one of these categories: {CATEGORIES}"
                },
                {
                    "role": "user",
                    "content": doc["content"][:4000]
                }
            ]
        )

        tag = response.choices[0].message.content.strip()

        tagged_results.append({
            "source": doc["source"],
            "tag": tag
        })

    return tagged_results