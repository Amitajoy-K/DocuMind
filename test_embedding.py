import os
from dotenv import load_dotenv
from google import genai

from embeddings import embed

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

sample_text = "Artificial Intelligence is a branch of computer science."

vector = embed(sample_text, client)

print("Embedding generated successfully!")
print("Vector length:", len(vector))
print("First 5 values:", vector[:5])