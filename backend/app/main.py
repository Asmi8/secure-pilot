from fastapi import FastAPI

app = FastAPI(
    title="SecurePilot API",
    description="AI Security Copilot for Modern Development Teams",
    version="1.0.0"
)


@app.get("/")
def health_check():
    return {
        "status": "running",
        "application": "SecurePilot"
    }
