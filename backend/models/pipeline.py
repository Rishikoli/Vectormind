from pydantic import BaseModel, Field
from typing import List, Dict, Optional

class Assumption(BaseModel):
    id: str
    text: str
    category: str
    impact: str = "High"

class ReasoningStep(BaseModel):
    step_number: int
    content: str
    based_on_assumptions: List[str]

class VerificationIssue(BaseModel):
    type: str  # logical, factual, consistency
    description: str
    severity: str  # minor, major, critical

class VerificationReport(BaseModel):
    status: str  # Valid, Partial, Incorrect
    issues: List[VerificationIssue]
    confidence_score: float = Field(..., ge=0.0, le=1.0)
    trust_index: str  # Low, Medium, High

class NumericalVerification(BaseModel):
    status: str
    code: str
    stdout: str
    stderr: str

class FinalVectorMindResponse(BaseModel):
    session_id: str
    query: str
    assumptions: List[Assumption]
    reasoning_chain: List[ReasoningStep]
    verification: VerificationReport
    numerical_verification: Optional[NumericalVerification] = None
    refinement_feedback: str
    final_answer: str
    citations: List[Citation]
    raw_llm_comparison: str
