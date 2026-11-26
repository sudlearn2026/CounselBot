
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from backend.app.api.dependencies import get_current_user
from backend.app.services.retrieval import search_and_rerank
from backend.app.services.answer_generator import generate_answer

router = APIRouter(prefix="/documents", tags=["Document RAG"])


class DocumentQuestionRequest(BaseModel):
    question: str


@router.post("/ask")
def ask_documents(
    request: DocumentQuestionRequest,
    current_user: dict = Depends(get_current_user)
):
    try:
        documents = search_and_rerank(
            query=request.question,
            user=current_user,
            retrieval_limit=20,
            final_limit=5
        )

        result = generate_answer(
            request.question,
            documents
        )

        return {
            "question": request.question,
            "answer": result["answer"],
            "sources": result["sources"],
            "retrieved_documents": len(documents),
            "user": current_user["username"],
            "role": current_user["role"]
        }

    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc)
        )
