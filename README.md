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