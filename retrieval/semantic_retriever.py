from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")


def is_table_chunk(text: str) -> bool:
    return "|" in text and "---" in text


def retrieve_relevant_chunks(query: str, chunks: list, top_k: int = 3):
    if not chunks:
        return []

    query_emb = model.encode(query, convert_to_tensor=True)
    chunk_embs = model.encode(chunks, convert_to_tensor=True)

    similarities = util.cos_sim(query_emb, chunk_embs)[0]

    scored_chunks = []

    for idx, score in enumerate(similarities):
        score = float(score)

        # 🔥 Table priority boost
        if is_table_chunk(chunks[idx]):
            score += 0.15   # small but meaningful boost

        scored_chunks.append((score, chunks[idx]))

    # Sort by score descending
    scored_chunks.sort(reverse=True, key=lambda x: x[0])

    return [chunk for _, chunk in scored_chunks[:top_k]]
