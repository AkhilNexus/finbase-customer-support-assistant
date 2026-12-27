
from app.services.document_loader import load_all_pdfs
from app.services.text_chunker import create_chunks
from app.services.embedding_service import EmbeddingService
from app.services.vector_store import VectorStore


# Step 1: Load PDFs
documents = load_all_pdfs("data")


# Step 2: Create chunks
chunks = create_chunks(
    documents,
    chunk_size=1000,
    overlap=200
)

print("\nTotal chunks:", len(chunks))


# Step 3: Generate embeddings
embedding_service = EmbeddingService()

embedded_chunks = embedding_service.generate_embeddings(chunks)


# Step 4: Initialize ChromaDB
vector_store = VectorStore()


# Step 5: Store embeddings
vector_store.add_documents(embedded_chunks)


# Step 6: Verify storage
count = vector_store.get_collection_count()

print("\nCHROMADB STORAGE RESULTS")
print("------------------------")

print("Total embedded chunks:", len(embedded_chunks))
print("Total stored chunks:", count)

print("\nChromaDB storage completed successfully!")
