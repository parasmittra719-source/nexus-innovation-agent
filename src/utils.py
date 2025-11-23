import os
from langchain_google_genai import ChatGoogleGenerativeAI

def get_llm(api_key: str = None):
    if not api_key:
        api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("Google API Key not provided")
    
    return ChatGoogleGenerativeAI(model="gemini-2.0-flash", google_api_key=api_key, temperature=0.7)
