import json
import hashlib
import os

from embeddings import embed


CACHE_FILE = "embeddings_cache.json"


def get_content_hash(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_cache():
    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    return {}


def save_cache(cache):
    with open(CACHE_FILE, "w", encoding="utf-8") as file:
        json.dump(cache, file)


def get_cached_embedding(text, source, client):
    cache = load_cache()

    content_hash = get_content_hash(text)
    cache_key = f"{source}:{content_hash}"

    if cache_key in cache:
        print(f"Using cached embedding for {source}")
        return cache[cache_key]["embedding"]

    print(f"Generating new embedding for {source}")

    vector = embed(text, client)

    cache[cache_key] = {
        "content_hash": content_hash,
        "embedding": list(vector)
    }

    save_cache(cache)

    return vector