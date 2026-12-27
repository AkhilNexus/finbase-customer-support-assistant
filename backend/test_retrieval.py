
from app.services.retrieval_service import RetrievalService

# Initialize retrieval service
retriever = RetrievalService()

# Customer question
question = "What documents are required for KYC verification?"

# Search relevant documents
results = retriever.search(question, top_k=5)

print("\nFINBASE SEMANTIC SEARCH RESULTS")
print("--------------------------------")

for index, result in enumerate(results, start=1):

    print(f"\nResult {index}")

    print("Source:", result["source"])
    print("Page:", result["page"])
    print("Similarity:", result["similarity"])

    print("Content:")
    print(result["text"][:500])

print("\nSemantic search completed successfully!")
