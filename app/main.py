from fastapi import FastAPI
import os
from datetime import datetime

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/version")
def version():
    return {
        "git_sha": os.getenv("GIT_SHA", "dev"),
        "build_time": os.getenv("BUILD_TIME", "unknown")
    }

@app.post("/heartbeat", status_code=202)
def heartbeat():
    return {"received_at": datetime.timezone.isoformat()}
