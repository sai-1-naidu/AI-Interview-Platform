from app.api.v1 import dashboard, resume
from app.models.interview import InterviewSession
from app.models.resume import Resume
from sqlalchemy.orm import Session

from app.models.dashboard import Dashboard
from app.schemas.dashboard import  DashboardUpdate


class DashboardService:

    @staticmethod
    def get_dashboard(db: Session, user_id: int):

        dashboard = (
        db.query(Dashboard)
        .filter(Dashboard.user_id == user_id)
        .first()
    )

        if not dashboard:
            return None

        resume = (
        db.query(Resume)
        .filter(Resume.user_id == user_id)
        .first()
    )

        interviews = (
        db.query(InterviewSession)
        .filter(InterviewSession.user_id == user_id)
        .order_by(InterviewSession.created_at.desc())
        .limit(5)
        .all()
    )

        recent = []

        for interview in interviews:

            recent.append({
            "id": interview.id,
            "date": interview.created_at.strftime("%d-%b"),
            "domain": interview.domain.name,
            "difficulty": interview.difficulty.level,
            "score": interview.score,
            "status": interview.status
        })

        return {
        "total_interviews": dashboard.total_interviews,
        "average_score": dashboard.average_score,
        "coding_score": dashboard.coding_score,
        "aptitude_score": dashboard.aptitude_score,
        "communication_score": dashboard.communication_score,
        "ats_score": dashboard.ats_score,
        "current_rank": dashboard.current_rank,
        "interview_streak": dashboard.interview_streak,
        "total_questions_answered": dashboard.total_questions_answered,
        "ai_recommendation": dashboard.ai_recommendation,

        "resume_uploaded": resume is not None,

        "accuracy": dashboard.average_score * 10,

        "recent_interviews": recent
    }

   
    @staticmethod
    def update_dashboard(
        db: Session,
        user_id: int,
        dashboard: DashboardUpdate
    ):

        db_dashboard = (
            db.query(Dashboard)
            .filter(Dashboard.user_id == user_id)
            .first()
        )

        if not db_dashboard:
            return None

        update_data = dashboard.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(
                db_dashboard,
                key,
                value
            )

        db.commit()

        db.refresh(db_dashboard)

        return db_dashboard

    @staticmethod
    def delete_dashboard(
        db: Session,
        user_id: int
    ):

        dashboard = (
            db.query(Dashboard)
            .filter(Dashboard.user_id == user_id)
            .first()
        )

        if not dashboard:
            return False

        db.delete(dashboard)

        db.commit()

        return True