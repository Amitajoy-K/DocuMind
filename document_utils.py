import re
from prompts import summarize, key_points, generate_questions


# Split document into sections
def split_sections(text):

    if re.search(r'(?m)^#{1,6}\s', text):

        sections = re.split(
            r'(?m)(?=^#{1,6}\s)',
            text
        )

    else:
        sections = re.split(r'\n\s*\n', text)

    sections = [
        section.strip()
        for section in sections
        if section.strip()
    ]

    return sections


# Summarize each section and combine
def summarize_document(sections, client, model):

    section_summaries = []

    for i, section in enumerate(sections, start=1):

        print(f"Summarizing section {i}...")

        response = client.models.generate_content(
            model=model,
            contents=summarize(section)
        )

        section_summaries.append(response.text)

    combined_text = "\n\n".join(section_summaries)

    print("\nGenerating final summary...")

    final_response = client.models.generate_content(
        model=model,
        contents=summarize(combined_text)
    )

    return final_response.text


# Extract important key points
def extract_key_points(combined_summary, client, model):

    print("Extracting key points...")

    response = client.models.generate_content(
        model=model,
        contents=key_points(combined_summary)
    )

    return response.text

   # Generate quiz questions from document
def quiz_me(combined_summary, client, model):

    print("Generating quiz questions...")

    response = client.models.generate_content(
        model=model,
        contents=generate_questions(combined_summary)
    )

    return response.text 