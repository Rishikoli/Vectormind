from typing import Dict, Any, List
from agents.gemini_client import call_gemini

def synthesize_scholarship(query: str, citations: list) -> Dict[str, Any]:
    """
    Agent 7: Scholar Synthesizer
    Analyzes multiple citations to find consensus and debate.
    """
    if not citations:
        return {"status": "No citations found", "consensus": "N/A", "debates": [], "gaps": []}

    citations_text = "\n".join([f"- Title: {c.get('title')}\n  Snippet: {c.get('snippet')}" for c in citations])
    
    prompt = f"""
    You are a Senior Research Librarian and Scholar.
    Query: {query}
    Citations from ArXiv:
    {citations_text}
    
    Your task is to synthesize these findings into a "Consensus Report".
    
    Return a JSON structure with:
    1. "consensus": A brief paragraph on the shared scientific understanding among these papers.
    2. "debates": A list of points where these papers or the field at large might disagree.
    3. "gaps": A list of unanswered questions or areas for further research.
    
    Return ONLY raw JSON.
    """
    
    result_raw = call_gemini(prompt)
    
    try:
        import json
        import re
        json_match = re.search(r'\{.*\}', result_raw, re.DOTALL)
        if json_match:
            return json.loads(json_match.group())
        return {"status": "Synthesis failed", "consensus": "Could not synthesize citations.", "debates": [], "gaps": []}
    except Exception as e:
        return {"status": "Error", "consensus": str(e), "debates": [], "gaps": []}
