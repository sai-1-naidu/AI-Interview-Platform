from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.question import (
    QuestionCreate,
    QuestionResponse
)

from app.services.question_service import QuestionService

router = APIRouter(
    prefix="/questions",
    tags=["Questions"]
)


@router.post(
    "/",
    response_model=QuestionResponse
)
def create_question(
    question: QuestionCreate,
    db: Session = Depends(get_db)
):

    return QuestionService.create_question(
        db,
        question
    )


@router.get(
    "/interview/{interview_id}",
    response_model=list[QuestionResponse]
)
def get_questions(
    interview_id: int,
    db: Session = Depends(get_db)
):

    return QuestionService.get_questions(
        db,
        interview_id
    )


@router.get(
    "/{question_id}",
    response_model=QuestionResponse
)
def get_question(
    question_id: int,
    db: Session = Depends(get_db)
):

    question = QuestionService.get_question(
        db,
        question_id
    )

    if not question:

        raise HTTPException(
            status_code=404,
            detail="Question not found"
        )

    return question