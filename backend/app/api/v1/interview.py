from app.models.interview import InterviewSession
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.auth.oauth2 import get_current_user

from app.models.user import User
from app.schemas.interview import (
    InterviewCreate,
    InterviewUpdate,
    InterviewResponse,
)

from app.services.interview_service import InterviewService

router = APIRouter(
    prefix="/interview",
    tags=["Interview"],
)


@router.get("/health")
def interview_health():
    return {
        "status": "OK",
        "message": "Interview API is running"
    }


@router.post(
    "/start",
    response_model=InterviewResponse
)
def start_interview(
    interview: InterviewCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    return InterviewService.start_interview(
        db=db,
        user_id=current_user.id,
        interview=interview,
    )


@router.get(
    "/{interview_id}",
    response_model=InterviewResponse
)
def get_interview(
    interview_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    interview = InterviewService.get_interview(
        db,
        interview_id,
    )

    if interview is None:
        raise HTTPException(
            status_code=404,
            detail="Interview not found",
        )

    return interview


@router.put(
    "/{interview_id}",
    response_model=InterviewResponse,
)
def update_interview(
    interview_id: int,
    interview: InterviewUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    updated = InterviewService.update_interview(
        db,
        interview_id,
        interview,
    )

    if updated is None:
        raise HTTPException(
            status_code=404,
            detail="Interview not found",
        )

    return updated


@router.post(
    "/{interview_id}/finish",
    response_model=InterviewResponse,
)
def finish_interview(
    interview_id: int,
    score: float,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    interview = InterviewService.finish_interview(
        db,
        interview_id,
        score,
    )

    if interview is None:
        raise HTTPException(
            status_code=404,
            detail="Interview not found",
        )

    return interview


@router.delete("/{interview_id}")
def delete_interview(
    interview_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    deleted = InterviewService.delete_interview(
        db,
        interview_id,
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Interview not found",
        )

    return {
        "message": "Interview deleted successfully"
    }

@router.get("/history")
def interview_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    interviews = (
        db.query(InterviewSession)
        .filter(
            InterviewSession.user_id == current_user.id
        )
        .order_by(
            InterviewSession.created_at.desc()
        )
        .all()
    )

    result = []

    for interview in interviews:

        result.append({

            "id": interview.id,

            "domain": interview.domain.name,

            "difficulty": interview.difficulty.name,

            "status": interview.status,

            "score": interview.score,

            "date": interview.created_at.strftime("%d-%m-%Y")

        })

    return result