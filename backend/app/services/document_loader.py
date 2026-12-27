
import pymupdf
from pathlib import Path


def load_pdf(file_path: str):
    """
    Extract text from a single PDF with page metadata.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"PDF not found: {file_path}")

    if path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported")

    documents = []

    with pymupdf.open(str(path)) as pdf:

        for page_number, page in enumerate(pdf, start=1):

            text = page.get_text("text").strip()

            if not text:
                continue

            documents.append({
                "text": text,
                "metadata": {
                    "source": path.name,
                    "page": page_number
                }
            })

    return documents


def load_all_pdfs(folder_path: str):
    """
    Extract text from all PDF files in a folder.
    """

    folder = Path(folder_path)

    if not folder.exists():
        raise FileNotFoundError(f"Folder not found: {folder_path}")

    if not folder.is_dir():
        raise NotADirectoryError(folder_path)

    all_documents = []

    pdf_files = sorted(folder.glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError("No PDF files found in data folder.")

    for pdf_file in pdf_files:

        documents = load_pdf(str(pdf_file))

        all_documents.extend(documents)

        print(
            f"Loaded {pdf_file.name}: "
            f"{len(documents)} text pages"
        )

    print(f"\nTotal pages extracted: {len(all_documents)}")

    return all_documents
