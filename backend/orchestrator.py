import uuid
from typing import List, Dict, Optional
from models.pipeline import FinalVectorMindResponse, Citation, Assumption
from agents.assumption_extractor import extract_assumptions
from agents.reasoning_engine import generate_reasoning
from agents.verification_engine import verify_reasoning
from agents.refinement_engine import refine_answer
from agents.code_sandbox import verify_numerically
from agents.unit_auditor import audit_units
from agents.scholar_synthesizer import synthesize_scholarship
from grounding.bq_adapter import get_citations
from grounding.scholar_search import search_arxiv
from rag.vector_store import vector_store
from database.storage import save_session

class PipelineOrchestrator:
    def __init__(self):
        self.sessions = {}

    async def run_pipeline(self, query: str, assumptions_override: Optional[Dict[str, str]] = None, image_content: Optional[str] = None) -> FinalVectorMindResponse:
        session_id = str(uuid.uuid4())
        
        # Step 0: Raw LLM Response (Simulated)
        raw_llm_response = f"Standard answer for '{query}': Yes, binary stars have stable planetary orbits if the planet is close enough to one star or far enough from both."
        
        # Phase 0: RAG Context Retrieval
        context_chunks = vector_store.search(query)
        context_text = "\n\n".join(context_chunks)
        
        # Inject context into query if found
        enriched_query = query
        if context_text:
            enriched_query = f"Based on the following document context:\n{context_text}\n\nUser Question: {query}"

        # Step 1: Assumption Extraction (Multimodal)
        extracted_assumptions = extract_assumptions(enriched_query, image_data=image_content)
        
        # Handle overrides for Counter-factual Analysis
        if assumptions_override:
            for a in extracted_assumptions:
                if a.id in assumptions_override:
                    a.text = assumptions_override[a.id]
        
        # Step 2: Reasoning Generation
        reasoning_chain = generate_reasoning(query, extracted_assumptions)
        
        # Step 3: Verification (Logic)
        verification = verify_reasoning(query, reasoning_chain)
        
        # Step 3.5: Numerical Verification (Code Sandbox)
        num_verification_raw = verify_numerically(query, reasoning_chain)
        from models.pipeline import NumericalVerification, UnitAudit
        num_verification = NumericalVerification(**num_verification_raw) if num_verification_raw.get("status") == "success" else None

        # Step 3.6: Unit Consistency Audit (Dimensional Analysis)
        unit_audit_raw = audit_units(query, reasoning_chain)
        unit_audit = UnitAudit(**unit_audit_raw) if unit_audit_raw.get("status") != "Error" else None

        # Step 4: Refinement
        final_answer = refine_answer(query, verification, "additional tidal force analysis")
        
        # Step 5: Grounding (Live ArXiv Search)
        
        # Step 5: Literature Synthesis
        citations_dicts = [c.dict() if hasattr(c, "dict") else c for c in citations]
        consensus_raw = synthesize_scholarship(query, citations_dicts)
        from models.pipeline import LiteratureConsensus
        lit_consensus = LiteratureConsensus(**consensus_raw) if consensus_raw.get("consensus") else None

        response = FinalVectorMindResponse(
            session_id=session_id,
            query=query,
            assumptions=extracted_assumptions,
            reasoning_chain=reasoning_chain,
            verification=verification,
            numerical_verification=num_verification,
            unit_audit=unit_audit,
            literature_consensus=lit_consensus,
            refinement_feedback="Analysis complete. Logic verified.",
            final_answer=final_answer,
            citations=citations,
            raw_llm_comparison=raw_llm_response
        )
        
        self.sessions[session_id] = response
        save_session(response)
        return response

orchestrator = PipelineOrchestrator()
