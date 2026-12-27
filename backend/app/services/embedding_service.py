from google import genai
from google.genai import types
import os


class EmbeddingService:

    def __init__(self):

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY is missing")

        self.client = genai.Client(api_key=api_key)

        self.model_name = "gemini-embedding-001"

        print("Gemini embedding service initialized!")

    def generate_embeddings(self, chunks):

        if not chunks:
            return []

        results = []

        for chunk in chunks:

            response = self.client.models.embed_content(
                model=self.model_name,
                contents=chunk["text"],
                config=types.EmbedContentConfig(
                    task_type="RETRIEVAL_DOCUMENT"
                )
            )

            results.append({
                "text": chunk["text"],
                "metadata": chunk["metadata"],
                "embedding": response.embeddings[0].values
            })

        return results

    def generate_query_embedding(self, question):

        response = self.client.models.embed_content(
            model=self.model_name,
            contents=question,
            config=types.EmbedContentConfig(
                task_type="RETRIEVAL_QUERY"
            )
        )

        return response.embeddings[0].values