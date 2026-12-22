
import os
import glob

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

all_chunks = []

pdf_files = glob.glob("documents/*.pdf")

for pdf_path in pdf_files:
    print("Processing:", pdf_path)

    text = extract_text(pdf_path)

    chunks = chunk_text(
        text,
        size=500,
        overlap=50,
        source=os.path.basename(pdf_path)
    )

    all_chunks.extend(chunks)

print("\nTotal PDF files:", len(pdf_files))
print("Total chunks:", len(all_chunks))

question = "Explain the important concepts in these documents."

results = retrieve(
    question,
    all_chunks,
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
