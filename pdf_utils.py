from pypdf import PdfReader


def extract_text(pdf_path):
    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def chunk_text(text, size=500, overlap=50, source="unknown"):
    chunks = []

    start = 0

    while start < len(text):
        end = start + size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append({
                "text": chunk,
                "source": source
            })

        start += size - overlap

    return chunks