
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.database import Base, engine
from app import models
from app.routes import conversation, messages

# Import working RAG service
from app.services.rag_service import generate_answer


# Create database tables
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="FinBase AI Customer Support Assistant",
    description="AI-powered FinTech customer support system",
    version="1.0.0"
)


# Allow frontend connections
# Allow frontend connections
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request model
class ChatRequest(BaseModel):
    question: str


# Register existing API routers
app.include_router(conversation.router)
app.include_router(messages.router)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to FinBase AI Customer Support Assistant",
        "status": "Backend is running successfully"
    }


# Health endpoint
@app.get("/health")
def health():
    return {"status": "healthy"}


# RAG Chat endpoint
@app.post("/api/chat")
def chat(request: ChatRequest):

    try:
        result = generate_answer(request.question)

        return {
            "success": True,
            "question": request.question,
            "answer": result["answer"],
            "sources": result["sources"]
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Chat processing failed: {str(e)}"
        )
