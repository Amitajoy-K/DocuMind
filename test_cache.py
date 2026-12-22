import os
from dotenv import load_dotenv
from google import genai

from embedding_cache import get_cached_embedding

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

sample_text = "Artificial Intelligence is a branch of computer science."

print("First call:")
vector1 = get_cached_embedding(
    sample_text,
    "AI_Notes.pdf",
    client
)

print("\nSecond call:")
vector2 = get_cached_embedding(
    sample_text,
    "AI_Notes.pdf",
    client
)

print("\nCache test completed!")
print("Both vectors are same:", vector1 == vector2)