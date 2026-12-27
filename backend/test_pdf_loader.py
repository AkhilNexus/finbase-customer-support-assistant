
from app.services.document_loader import load_all_pdfs

documents = load_all_pdfs("data")

print("\nPDF EXTRACTION RESULTS")
print("----------------------")

for document in documents[:3]:

    print("\nSource:", document["metadata"]["source"])
    print("Page:", document["metadata"]["page"])
    print("Extracted text:")
    print(document["text"][:300])

print("\nTotal pages extracted:", len(documents))
