from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
from app.api.endpoints import predictions, analysis
from app.core.config import settings

app = FastAPI(
    title="CricketSense API",
    description="AI-Driven Cricket Momentum & Win Probability Engine",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(predictions.router, prefix="/api/v1/predict", tags=["predictions"])
app.include_router(analysis.router, prefix="/api/v1/analyze", tags=["analysis"])

@app.get("/")
async def root():
    return {"message": "CricketSense API - AI Cricket Analytics Platform"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "1.0.0"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)