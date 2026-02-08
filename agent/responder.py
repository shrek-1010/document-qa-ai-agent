# agent/responder.py
import os
from google import genai


def generate_answer(context_chunks, user_query):
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    context_text = "\n\n".join(context_chunks)

    prompt = f"""
You are an enterprise Document Question Answering assistant.

Answer ONLY using the information present in the context.
If the answer is not present, say exactly:
"Answer not found in the provided documents."

Context:
{context_text}

Question:
{user_query}
"""

    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=prompt
    )

    return response.text.strip()
