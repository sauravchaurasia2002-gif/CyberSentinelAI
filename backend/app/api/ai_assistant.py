from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.database.connection import get_db
from backend.app.models import User
from backend.app.schemas.ai_assistant import (
    SecurityAssistantRequest,
    SecurityAssistantResponse
)
from backend.app.agents.security_assistant import ask_security_assistant
from backend.app.security.dependencies import require_role


router = APIRouter(
    prefix="/ai-assistant",
    tags=["AI Security Assistant"]
)


@router.post("/ask", response_model=SecurityAssistantResponse)
def ask_ai_assistant(
    request: SecurityAssistantRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_role("Admin", "Security Analyst")
    )
):
    try:
        answer = ask_security_assistant(
            db=db,
            question=request.question
        )

        return {"answer": answer}

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=502,
            detail=(
                "The AI assistant could not process your request. "
                "Please try again later."
            )
        )