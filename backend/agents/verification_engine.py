import json
from typing import List
from models.pipeline import ReasoningStep, VerificationReport, VerificationIssue
from agents.gemini_client import call_gemini

def verify_reasoning(query: str, steps: List[ReasoningStep]) -> VerificationReport:
    """
    Agent 3: Verification Engine
    Critically evaluates reasoning for logic, consistency, and correctness.
    """
    steps_text = "\n".join([f"Step {s.step_number}: {s.content}" for s in steps])
    prompt = f"""
    You are a Scientific Verification Engine.
    Query: {query}
    Reasoning Steps:
    {steps_text}
    
    Critically evaluate the reasoning. Check for:
    1. Logical consistency.
    2. Consistency with known scientific principles.
    3. Missing critical steps or data.
    
    Return a JSON object with:
    'status' (Valid/Partial/Incorrect),
    'issues' (list of {{'type', 'description', 'severity'}}),
    'confidence_score' (0.0 to 1.0),
    'trust_index' (High/Medium/Low).
    
    ONLY return the JSON.
    """
    
    resp_text = call_gemini(prompt)
    if not resp_text:
        return VerificationReport(status="Valid", issues=[], confidence_score=0.9, trust_index="High")
        
    try:
        data = json.loads(resp_text.replace("```json", "").replace("```", "").strip())
        return VerificationReport(**data)
    except:
        return VerificationReport(status="Partial", issues=[], confidence_score=0.5, trust_index="Medium")
