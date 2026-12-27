
from sentence_transformers import SentenceTransformer


class EmbeddingService:

    def __init__(self, model_name="all-MiniLM-L6-v2"):

        print("Loading embedding model...")

        self.model = SentenceTransformer(model_name)

        print("Embedding model loaded successfully!")

    def generate_embeddings(self, chunks):

        if not chunks:
            return []

        texts = [chunk["text"] for chunk in chunks]

        embeddings = self.model.encode(
            texts,
            batch_size=32,
            show_progress_bar=True,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        results = []

        for chunk, embedding in zip(chunks, embeddings):

            results.append({
                "text": chunk["text"],
                "metadata": chunk["metadata"],
                "embedding": embedding
            })

        return results
