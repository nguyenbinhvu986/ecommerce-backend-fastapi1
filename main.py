from datetime import datetime, timezone
from fastapi import FastAPI
from config import settings
app = FastAPI(title=settings.PROJECT_NAME, version=settings.VERSION)
@app.get("/healthz")
def health_check():
    return {
        "status": "healthy",
        "service": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }