from fastapi import FastAPI, HTTPException, UploadFile, File, Form, Response
from fastapi.responses import StreamingResponse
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
from utils.pdf_gen import generate_scientific_pdf
import io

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
        print(f"Analysis Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/analyze-v", response_model=FinalVectorMindResponse)
async def analyze_visual(
    prompt: str = Form(...),
    image: Optional[UploadFile] = File(None)
):
    """
    Multimodal analysis endpoint (Text + Image).
    """
    try:
        image_b64 = None
        if image:
            import base64
            image_content = await image.read()
            image_b64 = base64.b64encode(image_content).decode("utf-8")
        
        response = await orchestrator.run_pipeline(
            query=prompt,
            image_content=image_b64
        )
        return response
    except Exception as e:
        print(f"Visual Analysis Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))
@app.get("/export-pdf/{session_id}")
async def export_pdf(session_id: str):
    """
    Generates and returns a scientific PDF report for a session.
    """
    # Try to get from orchestrator memory first
    session_data = orchestrator.sessions.get(session_id)
    
    # Fallback: find it in local sessions
    if not session_data:
        all_sessions = list_sessions()
        for s in all_sessions:
            if s.get("session_id") == session_id:
                session_data = s
                break
    
    if not session_data:
        raise HTTPException(status_code=404, detail="Session not found")
    
    # If it's a pydantic model, convert to dict
    if hasattr(session_data, "dict"):
        data_dict = session_data.dict()
    else:
        data_dict = session_data

    pdf_bytes = generate_scientific_pdf(data_dict)
    
    return StreamingResponse(
        io.BytesIO(pdf_bytes),
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename=VectorMind_Report_{session_id}.pdf"}
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
