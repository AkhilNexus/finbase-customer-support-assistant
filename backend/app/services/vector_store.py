
import chromadb
from pathlib import Path


class VectorStore:

    def __init__(self):

        backend_dir = Path(__file__).resolve().parents[2]

        db_path = backend_dir / "chroma_db"

        self.client = chromadb.PersistentClient(
            path=str(db_path)
        )

        # Use a NEW collection for Gemini embeddings
        self.collection = self.client.get_or_create_collection(
            name="finbase_knowledge_gemini",
            metadata={"hnsw:space": "cosine"}
        )

        print("ChromaDB initialized successfully!")

    def add_documents(self, embedded_chunks):

        if not embedded_chunks:
            print("No documents to store.")
            return

        ids = []
        texts = []
        metadatas = []
        embeddings = []

        for item in embedded_chunks:

            metadata = item["metadata"]

            document_id = (
                f'{metadata["source"]}_'
                f'{metadata["page"]}_'
                f'{metadata["chunk_index"]}'
            )

            ids.append(document_id)
            texts.append(item["text"])
            metadatas.append(metadata)

            embedding = item["embedding"]

            # Support both NumPy arrays and Python lists
            if hasattr(embedding, "tolist"):
                embedding = embedding.tolist()

            embeddings.append(list(embedding))

        self.collection.upsert(
            ids=ids,
            documents=texts,
            metadatas=metadatas,
            embeddings=embeddings
        )

        print(f"Successfully stored {len(ids)} chunks!")

    def get_collection_count(self):

        return self.collection.count()
