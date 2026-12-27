
import chromadb
from pathlib import Path


class VectorStore:

    def __init__(self):

        # Store database inside the backend folder
        backend_dir = Path(__file__).resolve().parents[2]

        db_path = backend_dir / "chroma_db"

        self.client = chromadb.PersistentClient(
            path=str(db_path)
        )

        # Create or access collection
        self.collection = self.client.get_or_create_collection(
            name="finbase_knowledge",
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

        for index, item in enumerate(embedded_chunks):

            metadata = item["metadata"]

            document_id = (
                f'{metadata["source"]}_'
                f'{metadata["page"]}_'
                f'{metadata["chunk_index"]}'
            )

            ids.append(document_id)
            texts.append(item["text"])
            metadatas.append(metadata)
            embeddings.append(item["embedding"].tolist())

        # Upsert avoids duplicate IDs on repeated runs
        self.collection.upsert(
            ids=ids,
            documents=texts,
            metadatas=metadatas,
            embeddings=embeddings
        )

        print(f"Successfully stored {len(ids)} chunks!")

    def get_collection_count(self):

        return self.collection.count()
