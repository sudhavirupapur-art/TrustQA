
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.project_routes import router as project_router
from app.requirement_routes import router as requirement_router

app = FastAPI(
    title="TrustQA API",
    description="An Explainable, Risk-Aware Agentic Framework for Intelligent Software Quality Assurance",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(project_router)
app.include_router(requirement_router)
@app.get("/")
def root():
    return {
        "message": "Welcome to TrustQA",
        "status": "running",
    }


@app.get("/api/v1/health")
def health_check():
    return {
        "status": "healthy",
        "application": "TrustQA",
        "version": "0.1.0",
    }
