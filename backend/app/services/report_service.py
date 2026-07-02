from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.interview import InterviewSession
from app.models.question import Question
from app.models.answer import Answer
from app.models.feedback import Feedback


class ReportService:

    @staticmethod
    def generate_report(
        db: Session,
        interview_id: int
    ):

        interview = (
            db.query(InterviewSession)
            .filter(
                InterviewSession.id == interview_id
            )
            .first()
        )

        questions = (
            db.query(Question)
            .filter(
                Question.interview_id == interview_id
            )
            .all()
        )

        answers = (
            db.query(Answer)
            .join(
                Question,
                Question.id == Answer.question_id
            )
            .filter(
                Question.interview_id == interview_id
            )
            .all()
        )

        feedback = (
            db.query(
                func.avg(Feedback.technical_score),
                func.avg(Feedback.communication_score),
                func.avg(Feedback.confidence_score),
                func.avg(Feedback.grammar_score),
                func.avg(Feedback.overall_score)
            )
            .join(
                Answer,
                Answer.id == Feedback.answer_id
            )
            .join(
                Question,
                Question.id == Answer.question_id
            )
            .filter(
                Question.interview_id == interview_id
            )
            .first()
        )

        return {

            "interview_id": interview.id,

            "status": interview.status,

            "total_questions": len(questions),

            "answered_questions": len(answers),

            "technical_score": round(feedback[0] or 0,2),

            "communication_score": round(feedback[1] or 0,2),

            "confidence_score": round(feedback[2] or 0,2),

            "grammar_score": round(feedback[3] or 0,2),

            "overall_score": round(feedback[4] or 0,2)

        }