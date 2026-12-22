from fastapi import FastAPI

app = FastAPI(
    title="AI Incident Intelligence Platform",
    description="A AI-powered platform for managing and analyzing AI incidents.",
    version="0.1.0",
)

@app.get("/")
def root():
    return {
        "application": "AI Incident Intelligence Platform",
        "version": "0.1.0",
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }