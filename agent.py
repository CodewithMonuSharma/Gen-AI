import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class GeminiAgent:
    def __init__(self):
        # Retrieve the API Key from environment variables
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY environment variable is not set.")
        
        # Configure the Google Generative AI client
        genai.configure(api_key=api_key)
        
        # Initialize the model (using gemini-2.0-flash as authorized for this key)
        self.model = genai.GenerativeModel('gemini-2.0-flash')

    async def summarize(self, text: str) -> str:
        """
        Summarizes the provided text using Gemini.
        """
        if not text.strip():
            return "No text provided for summarization."

        prompt = f"Please provide a concise summary of the following text:\n\n{text}"
        
        try:
            # Generate the summary
            response = self.model.generate_content(prompt)
            
            # Extract and return the text from the response
            if response and response.text:
                return response.text.strip()
            
            # Handle cases where safety filters might block the response
            return "Could not generate summary (response may have been filtered)."
        except Exception as e:
            # Log the error for debugging
            print(f"Error calling Gemini API: {e}")
            raise e
