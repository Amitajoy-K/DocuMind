from document_utils import split_sections

# Read the document
with open("sample_document.md", "r", encoding="utf-8") as file:
    text = file.read()

# Split the document
sections = split_sections(text)

# Display results
print("Total sections:", len(sections))

for i, section in enumerate(sections, start=1):
    print(f"\nSection {i}:")
    print(section)