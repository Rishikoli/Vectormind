import json
from typing import List
from models.pipeline import Assumption
from agents.gemini_client import call_gemini

def extract_assumptions(query: str, domain_rules: List[str] = [], image_data: str = None) -> List[Assumption]:
    """
    Agent 1: Assumption Extractor
    Identifies hidden conditions required to answer the question.
    """
    prompt = f"""
    You are a Scientific Assumption Extractor. 
    Analyze the following query: '{query}'
    
    If an image is provided, examine it for critical physical constants, handwritten formulas, or experimental setups.
    
    Identify hidden assumptions, simplifications, or conditions required for a rigorous answer.
    Return a JSON list of objects with: 'id', 'text', 'category', 'impact' (High/Medium/Low).
    
    Example response format:
    [
      {{"id": "A1", "text": "Newtonian mechanics apply", "category": "Physics", "impact": "High"}}
    ]
    
    ONLY return the JSON.
    """
    
    resp_text = call_gemini(prompt, image_data=image_data)
    if not resp_text:
        # Fallback to mock if API fails
        return [Assumption(id="A1", text="Newtonian gravitational mechanics apply", category="Physics", impact="High")]
        
    try:
        # Clean up Markdown if present
        data = json.loads(resp_text.replace("```json", "").replace("```", "").strip())
        return [Assumption(**item) for item in data]
    except:
        return [Assumption(id="A1", text="General physical principles apply", category="General", impact="High")]
