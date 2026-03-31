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

class Citation(BaseModel):
    title: str
    source_url: Optional[str] = None
    relevance: str
    snippet: Optional[str] = None

class FinalVectorMindResponse(BaseModel):
    session_id: str
    query: str
    assumptions: List[Assumption]
    reasoning_chain: List[ReasoningStep]
    verification: VerificationReport
    refinement_feedback: str
    final_answer: str
    citations: List[Citation]
    raw_llm_comparison: str
