from fastapi import FastAPI

app = FastAPI(
    title="SentinelAI Fraud Detection System",
    description="AI-powered Fraud Detection with Proactive and Reactive Engines",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "system": "SentinelAI",
        "status": "running"
    }