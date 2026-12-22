
import os
from dotenv import load_dotenv
from google import genai

from pdf_utils import extract_text, chunk_text
from retrieval import retrieve
from rag import generate_answer

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = "gemini-3.5-flash-lite"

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

answer = generate_answer(
    question,
    results,
    client,
    model
)

print("\nQuestion:", question)
print("\nAnswer:", answer)

print("\nSource Documents:")
for item in results:
    print("-", item["source"])
