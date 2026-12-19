from google import genai
from dotenv import load_dotenv
import os

from document_utils import split_sections, summarize_document
from conversation import Conversation

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = "gemini-3.5-flash-lite"

# Read document
with open("sample_document.md", "r", encoding="utf-8") as file:
    text = file.read()

# Split document
sections = split_sections(text)

# Generate summary
summary = summarize_document(sections, client, MODEL)

print("\n========== DOCUMENT SUMMARY ==========")
print(summary)

# Start conversation
chat = Conversation(summary, client, MODEL)

print("\n========== DOCUMIND CHAT ==========")
print("Ask questions about the document.")
print("Type 'quit' to exit.")

while True:

    question = input("\nYou: ")

    if question.lower() == "quit":
        print("DocuMind: Goodbye!")
        break

    if not question.strip():
        print("Please enter a question.")
        continue

    answer = chat.ask(question)

    print("\nDocuMind:", answer)