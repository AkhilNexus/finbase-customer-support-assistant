
import os
from dotenv import load_dotenv
from google import genai

from app.services.retrieval_service import RetrievalService

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=api_key)

retriever = RetrievalService()


def generate_answer(question: str):

    # Retrieve relevant PDF chunks
    retrieved_results = retriever.search(
        question,
        top_k=5
    )

    if not retrieved_results:
        return {
            "answer": "I could not find relevant information in the available financial documents.",
            "sources": []
        }

    # Build context
    context = ""
    sources = []

    for result in retrieved_results:

        context += (
            f"\nSource: {result['source']}\n"
            f"Page: {result['page']}\n"
            f"Content: {result['text']}\n"
        )

        source = {
            "document": result["source"],
            "page": result["page"]
        }

        if source not in sources:
            sources.append(source)

    prompt = f"""
You are FinBase AI, a professional financial
customer support assistant.

Answer the customer using ONLY the provided context.

Rules:
1. Never invent financial information.
2. If information is missing, say so clearly.
3. Use simple professional English.
4. Include relevant source document and page references.
5. Never ask for passwords, OTPs or PINs.
6. Never claim to perform banking transactions.

CONTEXT:
{context}

CUSTOMER QUESTION:
{question}

Provide a clear and accurate answer.
"""

    # Generate answer using Gemini
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    answer = response.text or (
        "I could not generate an answer. Please try again."
    )

    return {
        "answer": answer,
        "sources": sources
    }
