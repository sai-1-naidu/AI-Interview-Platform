from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.user import User
from app.models.interview import InterviewSession


class LeaderboardService:

    @staticmethod
    def get_leaderboard(db: Session):

        leaderboard = (
            db.query(
                User.id,
                User.full_name,
                func.avg(InterviewSession.score).label("average_score"),
                func.count(InterviewSession.id).label("completed_interviews")
            )
            .join(
                InterviewSession,
                User.id == InterviewSession.user_id
            )
            .filter(
                InterviewSession.status == "Completed"
            )
            .group_by(
                User.id,
                User.full_name
            )
            .order_by(
                func.avg(InterviewSession.score).desc()
            )
            .all()
        )

        result = []

        rank = 1

        for user in leaderboard:

            result.append({

                "rank": rank,

                "user_id": user.id,

                "name": user.full_name,

                "average_score": round(
                    float(user.average_score or 0),
                    2
                ),

                "completed_interviews": user.completed_interviews

            })

            rank += 1

        return result