
from sqlalchemy.orm import Session

from app.models.answer import Answer
from app.schemas.answer import AnswerCreate

from app.models.question import Question
from app.models.feedback import Feedback
from app.ai.gemini_service import GeminiService


class AnswerService:

    
    @staticmethod
    def create_answer(
    db: Session,
    answer: AnswerCreate
):

        db_answer = Answer(

        question_id=answer.question_id,

        answer_text=answer.answer_text,

        transcript=answer.transcript,

        audio_path=answer.audio_path,

        time_taken=answer.time_taken

    )

        db.add(db_answer)

        db.commit()

        db.refresh(db_answer)


        question = (

        db.query(Question)

        .filter(
            Question.id == answer.question_id
        )

        .first()

    )

        ai_result = GeminiService.evaluate_answer(

        question.question_text,

        answer.answer_text

    )


        feedback = Feedback(
    answer_id=db_answer.id,

    technical_score=ai_result["technical_score"],

    communication_score=ai_result["communication_score"],

    confidence_score=ai_result["confidence_score"],

    grammar_score=ai_result["grammar_score"],

    problem_solving_score=ai_result.get(
        "problem_solving_score",
        0
    ),

    overall_score=ai_result["overall_score"],

    strengths=ai_result["strengths"],

    weaknesses=ai_result["weaknesses"],

    ai_feedback=ai_result["feedback"]
)
        db.add(feedback)

        db.commit()

        db.refresh(db_answer)

        return db_answer
    @staticmethod
    def get_answer(db: Session, answer_id: int):

        return (
            db.query(Answer)
            .filter(Answer.id == answer_id)
            .first()
        )

    @staticmethod
    def get_answers_by_question(
        db: Session,
        question_id: int
    ):

        return (
            db.query(Answer)
            .filter(
                Answer.question_id == question_id
            )
            .all()
        )
    @staticmethod

    def save_answer(
        db: Session,
        question_id: int,
        transcript: str,
        
    ):
        answer = Answer(
            question_id=question_id,
            answer_text=transcript,
            transcript=transcript,
            time_taken=0
        )

        db.add(answer)
        db.commit()
        db.refresh(answer)

        return answer