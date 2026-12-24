from fastapi import FastAPI
from backend.app.models.roundtable import (
    RoundtableRequest,
    RoundtableResponse,
)
from backend.app.orchestrator.roundtable_orchestrator import (
    RoundtableOrchestrator,
)

app = FastAPI(
    title="AciteCreatives AI Roundtable",
    description="Multi-Agent AI Business Intelligence Platform for Indian MSMEs",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "message": "AciteCreatives AI Roundtable API is running",
        "status": "active"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/roundtables", response_model=RoundtableResponse)
def create_roundtable(request: RoundtableRequest):
    return RoundtableResponse(
        topic=request.topic,
        tier=request.tier,
    )


@app.post("/roundtables/execute")
def execute_roundtable(request: RoundtableRequest):

    orchestrator = RoundtableOrchestrator()

    results = orchestrator.run_roundtable(
        topic=request.topic,
        business_context=request.business_context,
    )

    return {
        "topic": request.topic,
        "tier": request.tier,
        "status": "completed",
        "roundtable_results": results,
    }
