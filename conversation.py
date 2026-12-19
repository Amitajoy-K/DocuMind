class Conversation:

    def __init__(self, summary, client, model):

        self.summary = summary
        self.client = client
        self.model = model

        # Store conversation history
        self.history = []

    def ask(self, question):

        # Add previous conversation
        previous_chat = ""

        for item in self.history:
            previous_chat += (
                f"User: {item['question']}\n"
                f"Assistant: {item['answer']}\n"
            )

        prompt = f"""
You are DocuMind, a document assistant.

Use the following document summary to answer
the user's question accurately.

DOCUMENT SUMMARY:
{self.summary}

PREVIOUS CONVERSATION:
{previous_chat}

USER QUESTION:
{question}

Answer clearly using the document information.
If the answer is not available in the document,
say that clearly.
"""

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        answer = response.text

        # Save conversation history
        self.history.append({
            "question": question,
            "answer": answer
        })

        return answer