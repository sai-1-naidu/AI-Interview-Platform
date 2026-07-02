from sqlalchemy.orm import Session

from app.models.feedback import Feedback


class FeedbackService:

    @staticmethod
    def create_feedback(
        db: Session,
        answer_id: int,
        ai_result: dict
    ):

        feedback = Feedback(

            answer_id=answer_id,

            technical_score=ai_result.get(
                "technical_score", 0
            ),

            communication_score=ai_result.get(
                "communication_score", 0
            ),

            confidence_score=ai_result.get(
                "confidence_score", 0
            ),

            grammar_score=ai_result.get(
                "grammar_score", 0
            ),

            overall_score=ai_result.get(
                "overall_score", 0
            ),

            strengths=ai_result.get(
                "strengths", ""
            ),

            weaknesses=ai_result.get(
                "weaknesses", ""
            ),

            ai_feedback=ai_result.get(
                "feedback", ""
            )

        )

        db.add(feedback)

        db.commit()

        db.refresh(feedback)

        return feedback
    @staticmethod
    def get_feedback(db: Session, feedback_id: int):
        return (
            db.query(Feedback)
            .filter(Feedback.id == feedback_id)
            .first()
        )

    @staticmethod
    def get_feedback_by_answer(db: Session, answer_id: int):
        return (
            db.query(Feedback)
            .filter(Feedback.answer_id == answer_id)
            .first()
        )