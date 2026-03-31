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

def call_gemini(prompt: str, model_name: str = None, image_data: str = None, image_mime_type: str = "image/png"):
    """
    Calls Gemini. Supports Multimodal (Text + Image) inputs.
    """
    if not model_name:
        model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    
    # Method 1: Google AI Studio (API Key) via new google-genai
    api_key = os.getenv("GOOGLE_API_KEY")
    if api_key and api_key != "your_api_key_here":
        try:
            client = genai.Client(api_key=api_key)
            
            contents = [prompt]
            if image_data:
                # Expecting base64 string for image_data
                contents.append(genai.types.Part.from_bytes(
                    data=image_data,
                    mime_type=image_mime_type
                ))

            response = client.models.generate_content(
                model=model_name,
                contents=contents
            )
            if response.text:
                return response.text
        except Exception as e:
            print(f"DEBUG: AI Studio (google-genai) failed for {model_name}: {e}")

    # Method 2: Vertex AI (GCP Auth)
    try:
        from vertexai.generative_models import Part as VertexPart
        vertex_model_name = model_name.replace("models/", "")
        model = VertexModel(vertex_model_name)
        
        contents = [prompt]
        if image_data:
            import base64
            contents.append(VertexPart.from_data(
                data=base64.b64decode(image_data),
                mime_type=image_mime_type
            ))
            
        response = model.generate_content(contents)
        return response.text
    except Exception as e:
        print(f"DEBUG: Vertex AI Error for {model_name}: {e}")
        return None
