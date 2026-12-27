
def split_text(text, chunk_size=1000, overlap=200):
    """
    Split text into smaller overlapping chunks.
    """

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than chunk size")

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def create_chunks(documents, chunk_size=1000, overlap=200):
    """
    Create chunks while preserving PDF metadata.
    """

    all_chunks = []

    for document in documents:

        text = document["text"]

        metadata = document["metadata"]

        chunks = split_text(
            text,
            chunk_size,
            overlap
        )

        for index, chunk in enumerate(chunks):

            all_chunks.append({
                "text": chunk,
                "metadata": {
                    **metadata,
                    "chunk_index": index
                }
            })

    return all_chunks
