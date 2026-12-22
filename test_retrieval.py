import os
from dotenv import load_dotenv
from google import genai

from pdf_utils import extract_text, chunk_text
from retrieval import retrieve

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

pdf_path = "documents/AI_Notes.pdf"

text = extract_text(pdf_path)

chunks = chunk_text(
    text,
    size=500,
    overlap=50,
    source="AI_Notes.pdf"
)

question = "What is Artificial Intelligence?"

results = retrieve(
    question,
    chunks,
    client,
    top_k=3
)

print("\nRelevant PDF Content:\n")

for result in results:
    print("Source:", result["source"])
    print("Similarity:", result["score"])
    print("Content:", result["text"][:200])
    print("-" * 40)