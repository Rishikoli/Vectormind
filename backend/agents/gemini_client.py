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
        model_name = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
    
    # Normalizing model name for google-genai (ensure it doesn't have duplicate models/ prefix)
    genai_model = model_name
    if not genai_model.startswith("models/"):
        genai_model = f"models/{genai_model}"

    # Method 1: Google AI Studio (API Key) via new google-genai
    api_key = os.getenv("GOOGLE_API_KEY")
    if api_key and api_key != "your_api_key_here":
        try:
            client = genai.Client(api_key=api_key)
            response = client.models.generate_content(
                model=model_name, # Native client often handles short name or full name
                contents=prompt
            )
            if response.text:
                return response.text
        except Exception as e:
            print(f"DEBUG: AI Studio (google-genai) failed for {model_name}: {e}")

    # Method 2: Vertex AI (GCP Auth)
    try:
        # Vertex often needs the short name
        vertex_model_name = model_name.replace("models/", "")
        model = VertexModel(vertex_model_name)
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"DEBUG: Vertex AI Error for {model_name}: {e}")
        return None
