
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from backend.app.api.sql_routes import router as sql_router
from backend.app.api.document_routes import router as document_router

from backend.app.api.auth_routes import router as auth_router

app = FastAPI(
    title="CounselBot - Veridian Legal Hub",
    description="Secure Legal Document Q&A System",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to CounselBot",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


app.include_router(auth_router)
app.include_router(sql_router)
app.include_router(document_router)
