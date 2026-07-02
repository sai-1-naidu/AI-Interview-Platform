from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.feedback import (
    FeedbackCreate,
    FeedbackResponse
)

from app.services.feedback_service import FeedbackService

router = APIRouter(
    prefix="/feedback",
    tags=["Feedback"]
)


@router.post(
    "/",
    response_model=FeedbackResponse
)
def create_feedback(
    feedback: FeedbackCreate,
    db: Session = Depends(get_db)
):

    return FeedbackService.create_feedback(
        db,
        feedback
    )


@router.get(
    "/{answer_id}",
    response_model=FeedbackResponse
)
def get_feedback(
    answer_id: int,
    db: Session = Depends(get_db)
):

    feedback = FeedbackService.get_feedback(
        db,
        answer_id
    )

    if not feedback:

        raise HTTPException(
            status_code=404,
            detail="Feedback not found"
        )

    return feedback