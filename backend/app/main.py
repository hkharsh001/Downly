
from fastapi import FastAPI
from app.routes.health import router as health_router

app = FastAPI(
    title="Downly API",
    description="Cross-platform media downloader",
    version="0.1.0"
)

app.include_router(health_router)

@app.get("/")
async def root():
    return {
        "project": "Downly",
        "status": "online",
        "version": "0.1.0"
    }
    
