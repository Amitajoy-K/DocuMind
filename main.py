import os
from google import genai
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()

# Get API key
api_key = os.getenv("GEMINI_API_KEY")

# Check API key
if not api_key:
    raise ValueError("API key not found. Check your .env file.")

# Connect to Gemini
client = genai.Client(api_key=api_key)


# Function to summarize text
def summarize(text):

    prompt = f"""
    Summarize the following text in 3 clear bullet points.

    Text:
    {text}
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return response.text

    except Exception as e:
        return f"Error: Unable to generate summary. {e}"


# Command Line Interface
def main():

    print("===== DocuMind Text Summarizer =====")

    while True:

        file_path = input("\nEnter text file path (or type quit): ")

        if file_path.lower() == "quit":
            print("Thank you for using DocuMind!")
            break

        try:
            with open(file_path, "r", encoding="utf-8") as file:
                text = file.read()

            if not text.strip():
                print("Error: The file is empty.")
                continue

            print("\nGenerating summary...\n")

            summary = summarize(text)

            print("===== SUMMARY =====")
            print(summary)

        except FileNotFoundError:
            print("Error: File not found. Please check the path.")

        except PermissionError:
            print("Error: You do not have permission to read this file.")

        except Exception as e:
            print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()