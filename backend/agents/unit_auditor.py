from typing import Dict, Any, List
from agents.gemini_client import call_gemini
import re

def audit_units(query: str, reasoning_steps: list) -> Dict[str, Any]:
    """
    Agent 6: Unit Consistency Auditor
    Checks if the units and dimensions in the reasoning are physically sound.
    """
    steps_text = "\n".join([f"Step {s.get('step_number')}: {s.get('content')}" for s in reasoning_steps])
    
    prompt = f"""
    You are a Dimensional Analysis Expert.
    Query: {query}
    Reasoning Steps:
    {steps_text}
    
    Tasks:
    1. Extract all key formulas from the reasoning.
    2. Perform dimensional analysis for each formula using standard SI dimensions:
       L (Length), M (Mass), T (Time), I (Current), Θ (Temperature), N (Amount), J (Intensity).
    3. Check if the Left Hand Side (LHS) and Right Hand Side (RHS) dimensions match.
    4. Flag any inconsistencies (e.g., adding Velocity to Acceleration).
    
    Return a JSON-like structure with:
    {{
      "status": "Consistent" | "Inconsistent" | "Inconclusive",
      "findings": [
        {{ "formula": "F=ma", "lhs_dim": "MLT^-2", "rhs_dim": "MLT^-2", "match": true }},
        ...
      ],
      "warnings": ["List of any dimensional errors found"]
    }}
    
    Return ONLY the raw data.
    """
    
    result_raw = call_gemini(prompt)
    
    # Basic cleanup and parsing
    # In a real scenario, we'd use a regex or json.loads, 
    # but since Gemini might add chatter, we'll try to extract the JSON block.
    try:
        json_match = re.search(r'\{.*\}', result_raw, re.DOTALL)
        if json_match:
            import json
            return json.loads(json_match.group())
        return {"status": "Inconclusive", "findings": [], "warnings": ["Failed to parse auditor output"]}
    except Exception as e:
        return {"status": "Error", "findings": [], "warnings": [str(e)]}
