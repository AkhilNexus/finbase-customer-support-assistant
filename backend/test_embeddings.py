
from app.services.document_loader import load_all_pdfs
from app.services.text_chunker import create_chunks
from app.services.embedding_service import EmbeddingService

# Step 1: Load PDFs
documents = load_all_pdfs("data")

# Step 2: Create chunks
chunks = create_chunks(
    documents,
    chunk_size=1000,
    overlap=200
)

print("\nTotal chunks:", len(chunks))

# Step 3: Load embedding model
embedding_service = EmbeddingService()

# Step 4: Generate embeddings
embedded_chunks = embedding_service.generate_embeddings(chunks)

# Step 5: Display results
print("\nEMBEDDING RESULTS")
print("-----------------")

print("Total embedded chunks:", len(embedded_chunks))

if embedded_chunks:

    first_embedding = embedded_chunks[0]["embedding"]

    print("Source:", embedded_chunks[0]["metadata"]["source"])
    print("Page:", embedded_chunks[0]["metadata"]["page"])

    print("Embedding dimensions:", first_embedding.shape)

    print("First 10 vector values:")
    print(first_embedding[:10])

print("\nEmbeddings generated successfully!")
