from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

load_dotenv()

from app.agent.agent import run_contextguard_agent

app = FastAPI(
    title="ContextGuard",
    description="Context-aware DevSecOps security agent",
    version="0.1.0",
)

# Mount static folder
app.mount("/static", StaticFiles(directory="static"), name="static")


class InvestigationRequest(BaseModel):
    finding: str


@app.get("/")
def read_root():
    return FileResponse("static/index.html")


@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "contextguard", "llm_engine": "openrouter"}


@app.post("/api/investigate")
def investigate_finding(payload: InvestigationRequest):
    try:
        analysis = run_contextguard_agent(payload.finding)
        return {"status": "success", "result": analysis}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
