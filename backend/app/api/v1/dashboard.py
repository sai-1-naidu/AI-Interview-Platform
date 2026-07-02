from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database.database import get_db
from app.auth.oauth2 import get_current_user

from app.models.user import User
from app.models.interview import InterviewSession
from app.models.feedback import Feedback

from app.schemas.dashboard import (
    
    DashboardUpdate,
    DashboardResponse
)

from app.services.dashboard_service import DashboardService


router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


# ---------------- Dashboard CRUD ---------------- #

@router.get(
    "/",
    response_model=DashboardResponse
)
def get_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    dashboard = DashboardService.get_dashboard(
        db,
        current_user.id
    )

    if dashboard is None:
        raise HTTPException(
            status_code=404,
            detail="Dashboard not found"
        )

    return dashboard




@router.put(
    "/",
    response_model=DashboardResponse
)
def update_dashboard(
    dashboard: DashboardUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    updated = DashboardService.update_dashboard(
        db,
        current_user.id,
        dashboard
    )

    if updated is None:
        raise HTTPException(
            status_code=404,
            detail="Dashboard not found"
        )

    return updated


@router.delete("/")
def delete_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    deleted = DashboardService.delete_dashboard(
        db,
        current_user.id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Dashboard not found"
        )

    return {
        "message": "Dashboard deleted successfully"
    }


# ---------------- Dashboard Statistics ---------------- #

@router.get("/stats")
def get_dashboard_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    interviews = (
        db.query(InterviewSession)
        .filter(
            InterviewSession.user_id == current_user.id
        )
        .all()
    )

    total_interviews = len(interviews)

    completed = len(
        [i for i in interviews if i.status == "Completed"]
    )

    average_score = 0

    if total_interviews > 0:
        average_score = round(
            sum(i.score for i in interviews) /
            total_interviews,
            2
        )

    highest_score = max(
        [i.score for i in interviews],
        default=0
    )

    return {
        "user_name": current_user.full_name,
        "total_interviews": total_interviews,
        "completed_interviews": completed,
        "average_score": average_score,
        "highest_score": highest_score,
        "resume_status": "Uploaded",
        "accuracy": "89%"
    }