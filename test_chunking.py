from pdf_utils import extract_text, chunk_text

pdf_path = "documents/AI_Notes.pdf"

text = extract_text(pdf_path)

chunks = chunk_text(
    text,
    size=500,
    overlap=50,
    source="AI_Notes.pdf"
)

print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {i}")
    print("Source:", chunk["source"])
    print("Content:", chunk["text"][:100])