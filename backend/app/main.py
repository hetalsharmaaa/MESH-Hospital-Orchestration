from fastapi import FastAPI

app = FastAPI(
    title="MESH API",
    description="Multi-Agent Negotiation Engine for Hospital Orchestration",
    version="0.1.0",
)


@app.get("/health")
def health():
    return {"status": "ok", "service": "mesh-backend"}