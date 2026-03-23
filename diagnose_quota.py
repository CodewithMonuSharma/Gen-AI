import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

def diagnose():
    api_key = os.getenv("GEMINI_API_KEY")
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('models/gemini-2.0-flash')
    try:
        print("Testing Gemini API connection...")
        response = model.generate_content("Hello")
        print("Success! Gemini responded.")
    except Exception as e:
        print(f"FAILED: Gemini API returned an error: {e}")
        if "429" in str(e):
            print("\n>>> QUOTA EXCEEDED (429) detected. Please check Google AI Studio quota.")

if __name__ == "__main__":
    diagnose()
