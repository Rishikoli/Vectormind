from typing import List
from models.pipeline import VerificationReport, FinalVectorMindResponse
from agents.gemini_client import call_gemini

def refine_answer(query: str, verification: VerificationReport, feedback: str) -> str:
    """
    Agent 4: Refinement Engine
    Improves the answer using feedback from verification.
    """
    prompt = f"""
    You are a Scientific Refinement Engine.
    Query: {query}
    Verification Feedback: {feedback}
    Verification Status: {verification.status}
    
    Synthesize a final, accurate, and polished scientific answer.
    USE LATEX for all mathematical formulas (e.g., use $E=mc^2$ or $$\\frac{{a}}{{b}}$$).
    If the status was 'Partial' or 'Incorrect', ensure the refined answer addresses the identified issues.
    
    ONLY return the text of the final answer.
    """
    
    resp_text = call_gemini(prompt)
    return resp_text if resp_text else "Final answer could not be generated."
