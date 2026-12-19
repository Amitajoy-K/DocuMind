from google import genai
from dotenv import load_dotenv
import os

from document_utils import (
    split_sections,
    summarize_document,
    quiz_me
)

# Load API key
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

print("Total sections:", len(sections))

# Generate summary
summary = summarize_document(sections, client, MODEL)

# Generate quiz
quiz = quiz_me(summary, client, MODEL)

print("\n========== DOCUMIND QUIZ ==========")
print(quiz)