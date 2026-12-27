
from fastapi import FastAPI

app = FastAPI(
    title="Downly API",
    description="Cross-platform media downloader",
    version="0.1.0"
)

@app.get("/")
async def root():
    return {
        "project": "Downly",
        "status": "online",
        "version": "0.1.0"
    }

@app.get("/health")
async def health():
    return {"status": "healthy"}
    
