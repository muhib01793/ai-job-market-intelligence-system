
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import (
    PAKISTAN_DATA,
    GLOBAL_DATA,
    PAKISTAN_MODEL,
    GLOBAL_MODEL
)

from app.routes import api_router


app = FastAPI(
    title="AI Job Market Intelligence API",
    description="Pakistan and Global Job Market Analytics and ML API",
    version="1.0.0"
)


# React frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# Register all API routes in one place
app.include_router(api_router)


@app.get("/")
def home():
    return {
        "message": "AI Job Market Intelligence API is running",
        "version": "1.0.0",
        "status": "success"
    }


@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "datasets": {
            "pakistan": PAKISTAN_DATA.exists(),
            "global": GLOBAL_DATA.exists()
        },
        "models": {
            "pakistan": PAKISTAN_MODEL.exists(),
            "global": GLOBAL_MODEL.exists()
        }
    }


@app.get("/api/info")
def api_info():
    return {
        "project": "AI Job Market Intelligence System",
        "markets": ["Pakistan", "Global"],
        "features": [
            "Job Market Analytics",
            "Salary Intelligence",
            "Skills Intelligence",
            "Market Analytics",
            "Machine Learning Predictions",
            "Model Evaluation",
            "Data Quality Analysis"
        ]
    }
