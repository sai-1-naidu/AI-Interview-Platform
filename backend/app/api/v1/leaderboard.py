from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.auth.oauth2 import get_current_user

from app.models.user import User
from app.services.leaderboard_service import LeaderboardService

router = APIRouter(
    prefix="/leaderboard",
    tags=["Leaderboard"]
)


@router.get("/")
def leaderboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return LeaderboardService.get_leaderboard(db)