import vertexai
from vertexai.generative_models import GenerativeModel as VertexModel
from google import genai
import os

def init_vertex():
    """Initializes Vertex AI client."""
    # Vertex AI (Enterprise)
    project_id = os.getenv("GOOGLE_CLOUD_PROJECT")
    if project_id:
        location = os.getenv("GOOGLE_CLOUD_REGION", "us-central1")
        vertexai.init(project=project_id, location=location)

def call_gemini(prompt: str, model_name: str = None):
    """
    Calls Gemini. Tries AI Studio (API Key) first via google-genai, falls back to Vertex AI.
    """
    if not model_name:
        model_name = os.getenv("GEMINI_MODEL", "gemini-1.5-pro")
    
    # Method 1: Google AI Studio (API Key) via new google-genai
    api_key = os.getenv("GOOGLE_API_KEY")
    if api_key and api_key != "your_api_key_here":
        try:
            client = genai.Client(api_key=api_key)
            response = client.models.generate_content(
                model=model_name,
                contents=prompt
            )
            return response.text
        except Exception as e:
            print(f"AI Studio Error: {e}")

    # Method 2: Vertex AI (GCP Auth)
    try:
        model = VertexModel(model_name)
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"Vertex AI Error: {e}")
        return None
