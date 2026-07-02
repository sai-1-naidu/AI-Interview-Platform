from sqlalchemy.orm import Session

from app.models.question import Question
from app.schemas.question import QuestionCreate


class QuestionService:

    @staticmethod
    def create_question(db: Session, question: QuestionCreate):

        db_question = Question(
            **question.model_dump()
        )

        db.add(db_question)
        db.commit()
        db.refresh(db_question)

        return db_question

    @staticmethod
    def get_questions(db: Session, interview_id: int):

        return (
            db.query(Question)
            .filter(
                Question.interview_id == interview_id
            )
            .all()
        )

    @staticmethod
    def get_question(db: Session, question_id: int):

        return (
            db.query(Question)
            .filter(
                Question.id == question_id
            )
            .first()
        )