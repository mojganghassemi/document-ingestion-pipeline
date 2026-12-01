
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api.routes.files import router as files_router

app = FastAPI(
    title="Document Management System API",
    description="API for document ingestion and management",
    version="1.0.0"
)


# Allow requests from React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Register file routes
app.include_router(files_router)


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "message": "DMS API is running"
    }
