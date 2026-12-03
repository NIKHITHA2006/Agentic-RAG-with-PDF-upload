from groq import Groq
from config import GROQ_API_KEY, MODEL
from rag import retrieve

# Connect Groq
client = Groq(api_key=GROQ_API_KEY)

def call_llm(prompt):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content


def agent(query, db):
    # If PDF uploaded, use RAG
    if db is not None:
        context = retrieve(db, query)

        prompt = f"""
You are a helpful assistant.

Use ONLY the context below to answer.
If answer is not in context, say: Not found in document.

Context:
{context}

Question:
{query}
"""

        return call_llm(prompt)

    # If no PDF uploaded
    return call_llm(query)