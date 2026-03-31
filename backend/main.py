from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict
from agents.gemini_client import init_vertex
from dotenv import load_dotenv
import os
from rag.pdf_processor import extract_text_from_pdf
from rag.vector_store import vector_store
from orchestrator import orchestrator
from models.pipeline import FinalVectorMindResponse
from database.storage import list_sessions

# Load environment variables
load_dotenv()

app = FastAPI(title="VectorMind API")

# Initialize Vertex AI
init_vertex()

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QueryRequest(BaseModel):
    prompt: str
    assumptions_override: Optional[Dict[str, str]] = None

class AgentOutput(BaseModel):
    agent_id: str
    name: str
    output: str
    status: str

class VectorMindResponse(BaseModel):
    session_id: str
    raw_llm_response: str
    assumptions: Dict[str, str]
    reasoning_steps: List[str]
    verification_report: Dict[str, str]
    refinement: str
    confidence_score: float
    citations: List[Dict[str, str]]
    final_answer: str

@app.get("/")
async def root():
    return {"message": "VectorMind API is running"}

@app.get("/sessions")
async def get_sessions():
    """
    Retrieves all past analyses for the Second Brain graph.
    """
    return list_sessions()

@app.post("/upload-doc")
async def upload_document(file: UploadFile = File(...)):
    """
    Ingests a PDF document into the RAG vector store.
    """
    content = await file.read()
    text = extract_text_from_pdf(content)
    if text:
        vector_store.add_document(text, {"filename": file.filename})
        return {"status": "success", "message": f"Document {file.filename} ingested."}
    return {"status": "error", "message": "Failed to extract text from PDF."}

@app.post("/analyze", response_model=FinalVectorMindResponse)
async def analyze_query(request: QueryRequest):
    """
    Main analysis endpoint using the multi-agent pipeline.
    """
    try:
        response = await orchestrator.run_pipeline(
            query=request.prompt, 
            assumptions_override=request.assumptions_override
        )
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
