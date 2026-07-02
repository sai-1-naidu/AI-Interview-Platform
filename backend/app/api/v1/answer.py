from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.answer import (
    AnswerCreate,
    AnswerResponse
)

from app.services.answer_service import AnswerService

router = APIRouter(
    prefix="/answers",
    tags=["Answers"]
)


@router.post(
    "/",
    response_model=AnswerResponse
)
def create_answer(
    answer: AnswerCreate,
    db: Session = Depends(get_db)
):

    return AnswerService.create_answer(
        db,
        answer
    )


@router.get(
    "/{answer_id}",
    response_model=AnswerResponse
)
def get_answer(
    answer_id: int,
    db: Session = Depends(get_db)
):

    answer = AnswerService.get_answer(
        db,
        answer_id
    )

    if not answer:

        raise HTTPException(
            status_code=404,
            detail="Answer not found"
        )

    return answer


@router.get(
    "/question/{question_id}",
    response_model=list[AnswerResponse]
)
def get_answers_by_question(
    question_id: int,
    db: Session = Depends(get_db)
):

    return AnswerService.get_answers_by_question(
        db,
        question_id
    )