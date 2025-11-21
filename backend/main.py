"""
FastAPI Backend for RAN Log Analysis AI Agent
Fixed: Defines 'app' variable before using it in routes.
"""

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, Dict, Any
import uvicorn
import logging
from datetime import datetime
import traceback

# Import your custom modules
from agent.ran_log_analyzer import RANLogAnalyzer
from agent.llm_service import LLMService
from agent.log_parser import LogParser
from agent.ran_simulator import RANSimulator  # Added Simulator

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# --- 1. INITIALIZE APP (Must be first!) ---
app = FastAPI(title="RAN Log Analysis AI Agent", version="1.0.0")

# --- 2. SETUP MIDDLEWARE ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- 3. INITIALIZE SERVICES ---
llm_service = LLMService()
log_parser = LogParser()
ran_analyzer = RANLogAnalyzer(llm_service, log_parser)
ran_simulator = RANSimulator()

# --- 4. DEFINE MODELS ---
class LogRequest(BaseModel):
    logs: str
    layer_type: Optional[str] = "all"
    analysis_type: Optional[str] = "comprehensive"
    user_query: Optional[str] = None

class AnalysisResponse(BaseModel):
    status: str
    insights: Dict[str, Any]
    summary: str
    timestamp: str
    processed_logs_count: int

# --- 5. DEFINE ROUTES ---

@app.get("/")
async def root():
    return {"status": "running", "service": "RAN Log Analysis AI Agent"}

@app.post("/api/analyze", response_model=AnalysisResponse)
async def analyze_logs(request: LogRequest):
    """Analyze RAN logs and generate insights"""
    try:
        logger.info(f"Received analysis request. Query: {request.user_query}")
        
        # Call analyzer synchronously
        result = ran_analyzer.analyze(
            logs=request.logs,
            layer_type=request.layer_type,
            analysis_type=request.analysis_type,
            user_query=request.user_query
        )
        
        return AnalysisResponse(
            status="success",
            insights=result["insights"],
            summary=result["summary"],
            timestamp=datetime.now().isoformat(),
            processed_logs_count=result["log_count"]
        )
    
    except Exception as e:
        logger.error(f"CRITICAL ERROR: {str(e)}")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Server Error: {str(e)}")

@app.post("/api/analyze/upload")
async def analyze_uploaded_file(
    file: UploadFile = File(...),
    layer_type: str = "all",
    analysis_type: str = "comprehensive"
):
    """Upload and analyze log file"""
    try:
        content = await file.read()
        logs = content.decode('utf-8', errors='ignore')
        
        logger.info(f"Processing uploaded file: {file.filename}")
        
        result = ran_analyzer.analyze(
            logs=logs,
            layer_type=layer_type,
            analysis_type=analysis_type
        )
        
        return AnalysisResponse(
            status="success",
            insights=result["insights"],
            summary=result["summary"],
            timestamp=datetime.now().isoformat(),
            processed_logs_count=result["log_count"]
        )
    
    except Exception as e:
        logger.error(f"CRITICAL ERROR: {str(e)}")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Server Error: {str(e)}")

@app.post("/api/simulate")
async def run_simulation():
    """Run a RAN network simulation"""
    try:
        logger.info("Starting simulation...")
        result = ran_simulator.run_simulation(duration_seconds=20)
        return {
            "status": "success",
            "logs": result["logs_text"],
            "chart_data": result["chart_data"]
        }
    except Exception as e:
        logger.error(f"Simulation failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/layers")
async def get_supported_layers():
    return {
        "layers": [
            {"id": "phy", "name": "Physical Layer", "description": "PHY layer logs"},
            {"id": "mac", "name": "MAC Layer", "description": "Media Access Control logs"},
            {"id": "rlc", "name": "RLC Layer", "description": "Radio Link Control logs"},
            {"id": "pdcp", "name": "PDCP Layer", "description": "Packet Data Convergence Protocol logs"},
            {"id": "all", "name": "All Layers", "description": "Analyze all RAN layers"}
        ]
    }

@app.get("/api/sample-logs")
async def get_sample_logs():
    return {"sample_logs": ran_analyzer.get_sample_logs()}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=False)