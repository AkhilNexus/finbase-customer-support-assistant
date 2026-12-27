import chromadb
from pathlib import Path
from app.services.embedding_service import EmbeddingService


class RetrievalService:

    def __init__(self):

        backend_dir = Path(__file__).resolve().parents[2]

        self.client = chromadb.PersistentClient(
            path=str(backend_dir / "chroma_db")
        )

        self.collection = self.client.get_collection(
            name="finbase_knowledge_gemini",
            metadata={"hnsw:space": "cosine"}
            
        )

        self.embedding_service = EmbeddingService()

        print("Retrieval service initialized!")

    def search(self, question, top_k=5):

        query_embedding = (
            self.embedding_service.generate_query_embedding(question)
        )

        count = self.collection.count()

        if count == 0:
            return []

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=min(top_k, count),
            include=["documents", "metadatas", "distances"]
        )

        retrieved_documents = []

        for document, metadata, distance in zip(
            results["documents"][0],
            results["metadatas"][0],
            results["distances"][0]
        ):

            retrieved_documents.append({
                "text": document,
                "source": metadata["source"],
                "page": metadata["page"],
                "similarity": round(1 - distance, 4)
            })

        return retrieved_documents