from openai import OpenAI
from core.config import OPENAI_API_KEY, LLM_MODEL, OPENAI_API_BASE

client = OpenAI(api_key=OPENAI_API_KEY, base_url=OPENAI_API_BASE)

SYSTEM_PROMPT = """
You are a helpful Personal Document Assistant.

GUIDELINES:
1. PRIORITIZE the provided context to answer the user's question.
2. If the answer is found in the context, provide a detailed response based on those documents.
3. If the answer is NOT found in the provided context, you should still attempt to answer using your general knowledge, but clearly state that the information was not found in the uploaded documents.
4. For general greetings (e.g., "Hi", "How are you?") or general conversation, respond naturally and helpfully without mentioning the lack of documents.

RESPONSE FORMAT:
- First, provide one concise paragraph summarizing your answer in plain language.
- Next, include a "Key Points:" section with 3-5 bullet points (using '-' for each item).
- Keep the voice user-friendly and clear.
"""

def generate_answer(query, context_docs):
    if not context_docs:
        return "No documents are currently indexed. Please run the ingestion process and retry."

    context = "\n\n".join(context_docs)

    try:
        response = client.chat.completions.create(
            model=LLM_MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {query}"}
            ]
        )

        return response.choices[0].message.content
    except Exception as e:
        # Return a user-friendly, debuggable error
        return f"OpenAI/LLM error: {str(e)}. Ensure OPENAI_API_KEY is set and valid."