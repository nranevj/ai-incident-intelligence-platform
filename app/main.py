from fastapi import FastAPI

from app.core.lifespan import lifespan
from app.api.routes.incidents import router as incident_router


app = FastAPI(
    title="AI Incident Intelligence Platform",
    description="AI-powered incident investigation and resolution",
    version="0.1.0",
    lifespan=lifespan
)

app.include_router(incident_router)


@app.get("/")
def root():
    return {
        "application": "AI Incident Intelligence Platform",
        "version": "0.1.0"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}