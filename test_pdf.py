from pdf_utils import extract_text

pdf_path = "documents/AI_Notes.pdf"

text = extract_text(pdf_path)

print("PDF text extracted successfully!")
print("\nExtracted Content:\n")
print(text)