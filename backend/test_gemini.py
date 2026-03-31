import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

def test_genai():
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("Error: GOOGLE_API_KEY not found in .env")
        return
    
    print(f"Testing with API Key: {api_key[:5]}...")
    client = genai.Client(api_key=api_key)
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents="Hello, world!"
        )
        print(f"Success! Response: {response.text}")
    except Exception as e:
        print(f"Failed! Error: {e}")

if __name__ == "__main__":
    test_genai()
