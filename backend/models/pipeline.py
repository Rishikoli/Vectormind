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
    plot_data: Optional[List[Dict[str, Any]]] = None

class UnitFinding(BaseModel):
    formula: str
    lhs_dim: str
    rhs_dim: str
    match: bool

class UnitAudit(BaseModel):
    status: str
    findings: List[UnitFinding]
    warnings: List[str]

class LiteratureConsensus(BaseModel):
    consensus: str
    debates: List[str]
    gaps: List[str]

class FinalVectorMindResponse(BaseModel):
    session_id: str
    query: str
    assumptions: List[Assumption]
    reasoning_chain: List[ReasoningStep]
    verification: VerificationReport
    numerical_verification: Optional[NumericalVerification] = None
    unit_audit: Optional[UnitAudit] = None
    literature_consensus: Optional[LiteratureConsensus] = None
    refinement_feedback: str
    final_answer: str
    citations: List[Citation]
    raw_llm_comparison: str
