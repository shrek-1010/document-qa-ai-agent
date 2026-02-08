def chunk_text(text: str, chunk_size: int = 400, overlap: int = 50):
    """
    Split text into overlapping chunks suitable for LLM processing.
    """
    words = text.split()
    chunks = []

    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk_words = words[start:end]
        chunk_text = " ".join(chunk_words)

        chunks.append(chunk_text)

        # move forward with overlap
        start = end - overlap
        if start < 0:
            start = 0

    return chunks
