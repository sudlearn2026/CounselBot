from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from backend.app.api.dependencies import get_current_user
from backend.app.services.sql_query_generator import ask_sql_question
from backend.app.services.sql_answer_generator import generate_sql_answer

router = APIRouter(prefix="/sql", tags=["SQL RAG"])


class SQLQuestionRequest(BaseModel):
    question: str


@router.post("/ask")
def ask_sql(
    request: SQLQuestionRequest,
    current_user: dict = Depends(get_current_user)
):
    try:
        result = ask_sql_question(
            request.question,
            current_user
        )

        answer = generate_sql_answer(
            request.question,
            result["results"]
        )

        return {
            "question": request.question,
            "answer": answer,
            "sql": result["sql"],
            "record_count": result["record_count"],
            "user": current_user["username"],
            "role": current_user["role"]
        }

    except PermissionError as exc:
        raise HTTPException(
            status_code=403,
            detail=str(exc)
        )

    except ValueError as exc:
        raise HTTPException(
            status_code=403,
            detail=str(exc)
        )