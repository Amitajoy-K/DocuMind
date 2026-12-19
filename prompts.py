# DocuMind - Prompt Templates

SYSTEM_PROMPT = """
You are DocuMind, an AI document assistant.
Your job is to understand documents and provide
accurate, clear and helpful information.

Use only the information available in the given document.
Do not invent facts or add unrelated information.
"""

def summarize(text):
    return f"""
{SYSTEM_PROMPT}

Task: Summarize the following document clearly.

Document:
{text}

Provide a short and meaningful summary.
"""

def key_points(text):
    return f"""
{SYSTEM_PROMPT}

Task: Extract 5 to 8 important key points
from the following document.

Document:
{text}

Give the answer as bullet points.
"""

def generate_questions(text):
    return f"""
{SYSTEM_PROMPT}

Task: Generate 3 to 5 questions with answers
based on the following document.

Document:
{text}

Make the questions useful for student revision.
Include the correct answer for each question.
"""