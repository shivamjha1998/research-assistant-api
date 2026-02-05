from google import genai
from google.genai import types
import os
from dotenv import load_dotenv

load_dotenv()

class GeminiClient:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY environment variable is not set")
        
        self.client = genai.Client(api_key=api_key)

    def search_and_summarize(self, query: str) -> str:
        prompt = f"""
        Research the following topic and provide a comprehensive summary based on the latest information available on the web.
        
        Topic: {query}
        
        Please structure your response with:
        1. Executive Summary
        2. Key Findings
        3. Detailed Analysis
        4. Sources (if available from grounding)
        """
        
        try:
            # Using gemstone-2.0-flash as it supports google_search tool
            response = self.client.models.generate_content(
                model='gemini-flash-latest',
                contents=prompt,
                config=types.GenerateContentConfig(
                    tools=[types.Tool(google_search=types.GoogleSearch())]
                )
            )
            return response.text
        except Exception as e:
            print(f"Error during Gemini generation: {e}")
            return f"Error: Failed to perform research. Details: {str(e)}"
