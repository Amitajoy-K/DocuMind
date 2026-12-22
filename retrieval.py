import math
from embeddings import embed
from embedding_cache import get_cached_embedding

def cosine_similarity(a, b):
    dot_product = sum(x * y for x, y in zip(a, b))

    magnitude_a = math.sqrt(sum(x * x for x in a))
    magnitude_b = math.sqrt(sum(y * y for y in b))

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)

    from embeddings import embed
from embedding_cache import get_cached_embedding


def retrieve(question, chunks, client, top_k=3):
    question_vector = embed(question, client)

    results = []

    for chunk in chunks:
        chunk_vector = get_cached_embedding(
            chunk["text"],
            chunk["source"],
            client
        )

        score = cosine_similarity(
            question_vector,
            chunk_vector
        )

        results.append({
            "text": chunk["text"],
            "source": chunk["source"],
            "score": score
        })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:top_k]