
from app.services.document_loader import load_all_pdfs
from app.services.text_chunker import create_chunks

# Step 1: Load PDF documents
documents = load_all_pdfs("data")

# Step 2: Create text chunks
chunks = create_chunks(
    documents,
    chunk_size=1000,
    overlap=200
)

# Step 3: Display results
print("\nTEXT CHUNKING RESULTS")
print("---------------------")

print("Total PDF pages:", len(documents))
print("Total chunks:", len(chunks))

# Step 4: Display first three chunks
for chunk in chunks[:3]:

    print("\nSource:", chunk["metadata"]["source"])
    print("Page:", chunk["metadata"]["page"])
    print("Chunk:", chunk["metadata"]["chunk_index"])

    print("Text:")
    print(chunk["text"][:300])

print("\nText chunking completed successfully!")
