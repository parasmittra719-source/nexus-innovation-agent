import os
import google.generativeai as genai
import getpass

def list_available_models():
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("Enter your Google API Key:")
        api_key = getpass.getpass()
    
    if not api_key:
        print("Error: No API Key provided.")
        return

    genai.configure(api_key=api_key)

    print("\nChecking available models for your API key...\n")
    try:
        found_any = False
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                print(f"- {m.name}")
                found_any = True
        
        if not found_any:
            print("No models found that support 'generateContent'. Check your API key permissions.")
            
    except Exception as e:
        print(f"Error listing models: {e}")

if __name__ == "__main__":
    list_available_models()
