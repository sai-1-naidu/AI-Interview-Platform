from app.models.answer import Answer
from app.models.feedback import Feedback
from app.models.question import Question
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.interview import InterviewSession


class AnalyticsService:

    @staticmethod
    def get_dashboard(db: Session, user_id: int):

        interviews = (
            db.query(InterviewSession)
            .filter(InterviewSession.user_id == user_id)
            .order_by(InterviewSession.created_at)
            .all()
        )

        total = len(interviews)

        completed = len([
            i for i in interviews
            if i.status == "Completed"
        ])

        scores = [
            i.score for i in interviews
            if i.score is not None
        ]

        history = []

        for interview in interviews:

            history.append({

                "date": interview.created_at.strftime("%d-%b"),

                "score": interview.score or 0,

                "domain": interview.domain.name,

                "difficulty": interview.difficulty.level,

            })

        skill_avg = (
        db.query(
        func.avg(Feedback.technical_score),
        func.avg(Feedback.communication_score),
        func.avg(Feedback.confidence_score),
        func.avg(Feedback.grammar_score),
    )
        .join(
        Answer,
        Answer.id == Feedback.answer_id
    )
    .join(
        Question,
        Question.id == Answer.question_id
    )
    .join(
        InterviewSession,
        InterviewSession.id == Question.interview_id
    )
    .filter(
        InterviewSession.user_id == user_id
    )
    .first()
    )
        return {

            "total_interviews": total,

            "completed_interviews": completed,

            "average_score": round(sum(scores) / len(scores), 2) if scores else 0,

            "highest_score": max(scores) if scores else 0,

            "history": history,
            "technical_average": round(skill_avg[0] or 0, 2),

"communication_average": round(skill_avg[1] or 0, 2),

"confidence_average": round(skill_avg[2] or 0, 2),

"grammar_average": round(skill_avg[3] or 0, 2),

        }