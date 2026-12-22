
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

print("Loading PDF documents...")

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

print("\nDocuments loaded successfully!")
print("Total PDFs:", len(pdf_files))
print("Total chunks:", len(all_chunks))

print("\nYou can now ask questions!")
print("Example: /ask What is Artificial Intelligence?")
print("Type 'quit' to exit.\n")


while True:
    user_input = input("You: ").strip()

    if user_input.lower() == "quit":
        print("Thank you for using DocuMind!")
        break

    if user_input.lower().startswith("/ask "):
        question = user_input[5:].strip()

        if not question:
            print("Please enter a question after /ask.")
            continue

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

        print("\nDocuMind:", answer)

        print("\nSources:")
        for item in results:
            print("-", item["source"])

        print()

    else:
        print("Use /ask followed by your question.")
