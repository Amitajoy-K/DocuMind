from google import genai
from dotenv import load_dotenv
import os

from document_utils import split_sections, summarize_document, extract_key_points

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = "gemini-3.5-flash-lite"

# Read document
with open("sample_document.md", "r", encoding="utf-8") as file:
    text = file.read()

# Split sections
sections = split_sections(text)

# Generate combined summary
summary = summarize_document(sections, client, MODEL)

# Extract key points
points = extract_key_points(summary, client, MODEL)

print("\n========== KEY POINTS ==========")
print(points)