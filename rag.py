
def generate_answer(question, results, client, model):
    context = ""

    for item in results:
        context += (
            f"\nSource: {item['source']}\n"
            f"Content: {item['text']}\n"
        )

    prompt = f"""
You are a document question-answering assistant.

Answer the question using ONLY the information
provided in the context.

If the answer is not available in the context,
reply: "Not found in the documents."

Do not use outside knowledge.

Context:
{context}

Question:
{question}

Answer:
"""

    response = client.models.generate_content(
        model=model,
        contents=prompt
    )

    return response.text
