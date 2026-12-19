from google import genai
from dotenv import load_dotenv
import os

from document_utils import split_sections, summarize_document

# Load API key
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Use the same working model from Week 1
MODEL = "gemini-3.5-flash-lite"

# Read document
with open("sample_document.md", "r", encoding="utf-8") as file:
    text = file.read()

# Split document
sections = split_sections(text)

print("Total sections:", len(sections))

# Summarize document
final_summary = summarize_document(sections, client, MODEL)

print("\n========== FINAL SUMMARY ==========")
print(final_summary)