import json
from typing import List
from models.pipeline import Assumption, ReasoningStep
from agents.gemini_client import call_gemini

def generate_reasoning(query: str, assumptions: List[Assumption]) -> List[ReasoningStep]:
    """
    Agent 2: Reasoning Engine
    Generates step-by-step explanation using assumptions.
    """
    assumptions_text = "\n".join([f"- {a.id}: {a.text}" for a in assumptions])
    prompt = f"""
    You are a Scientific Reasoning Engine.
    Query: {query}
    Assumptions:
    {assumptions_text}
    
    Provide a step-by-step logical reasoning to answer the query.
    USE LATEX for all mathematical formulas (e.g., use $E=mc^2$ or $$\\frac{{a}}{{b}}$$).
    
    Return a JSON list of objects with: 'step_number', 'content', 'based_on_assumptions' (list of IDs).
    
    ONLY return the JSON.
    """
    
    resp_text = call_gemini(prompt)
    if not resp_text:
        return [ReasoningStep(step_number=1, content="Calculate initial parameters", based_on_assumptions=["A1"])]
        
    try:
        data = json.loads(resp_text.replace("```json", "").replace("```", "").strip())
        return [ReasoningStep(**item) for item in data]
    except:
        return [ReasoningStep(step_number=1, content="Error parsing reasoning", based_on_assumptions=[])]
