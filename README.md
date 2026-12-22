# DocuMind – AI Text Summarizer

## Project Description

DocuMind is a Python-based AI text summarization application that uses Google's Gemini API to summarize text files into three clear bullet points.

## Features

- Reads text from .txt files.
- Generates AI-powered summaries.
- Uses Google Gemini API.
- Secure API key management using environment variables.
- Handles missing files and empty files.
- Provides a simple command-line interface.

## Technologies Used

- Python 3.14
- Google Gemini API
- Google Gen AI SDK
- Python-dotenv
- VS Code

## Project Structure

DocuMind/
- main.py
- sample.txt
- .env
- .gitignore
- README.md

## Installation

1. Install Python.
2. Install the required packages:

   pip install google-genai python-dotenv

3. Create a .env file in the project folder.
4. Add your Gemini API key:

   GEMINI_API_KEY=your_actual_api_key

## How to Run

Run the application:

   python main.py

Enter the text file name:

   sample.txt

The application generates a summary using Gemini AI.

Type quit to exit.

## Error Handling

- Missing file detection.
- Empty file detection.
- API error handling.
- Permission error handling.

## Author

Amita K

## Project Status

Week 1 – Completed

## Week 2 - Prompt Templates and Document Processing

DocuMind has been upgraded with document processing
and multiple AI-powered features.

### New Features

1. **Document Section Splitting**
   - Splits Markdown documents into individual sections.
   - Detects Markdown headings and blank lines.

2. **Document Summarization**
   - Summarizes each section separately.
   - Combines individual summaries into one final summary.

3. **Key Points Extraction**
   - Extracts 5-8 important points from the document.

4. **Quiz Generation**
   - Generates 3-5 questions with answers.
   - Useful for student revision.

5. **Conversation Follow-up**
   - Allows users to ask questions about the document.
   - Maintains conversation history.
   - Provides context-aware answers.

### Week 2 Files

- `prompts.py` - Prompt templates.
- `document_utils.py` - Section splitting and summarization.
- `conversation.py` - Conversation management.
- `sample_document.md` - Multi-section sample document.
- `test_sections.py` - Section splitting test.
- `test_summary.py` - Summary test.
- `test_key_points.py` - Key points test.
- `test_quiz.py` - Quiz test.
- `test_conversation.py` - Follow-up conversation test.

### Run Week 2 Tests

```bash
python test_sections.py
python test_summary.py
python test_key_points.py
python test_quiz.py
python test_conversation.py
```

### Project Status

Week 1 and Week 2 completed.


## Week 3 – Retrieval-Augmented Generation (RAG)

### Features
- Extract text from PDF documents using PyPDF.
- Split documents into chunks with overlapping text.
- Generate text embeddings using Gemini Embeddings API.
- Cache embeddings using JSON.
- Calculate cosine similarity.
- Retrieve relevant document chunks based on user questions.
- Generate answers using retrieved document context.
- Display source PDF filenames.
- Support multiple PDF documents.
- Interactive /ask command for asking questions.

### Technologies Used
- Python
- Google Gemini API
- PyPDF
- JSON
- Python-dotenv

### How to Run

1. Install dependencies:

   pip install -r requirements.txt

2. Add your Gemini API key to the .env file:

   GEMINI_API_KEY=your_api_key

3. Place PDF files inside the documents folder.

4. Run the application:

   python rag_chat.py

5. Ask questions:

   /ask What is Artificial Intelligence?

6. Type quit to exit.
