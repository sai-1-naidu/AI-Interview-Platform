from app.api.v1 import interview
from app.api.v1 import dashboard
from sqlalchemy.orm import Session
from datetime import datetime

from app.models.interview import InterviewSession
from app.schemas.interview import (
    InterviewCreate,
    InterviewUpdate
)
from app.ai.gemini_service import GeminiService
from app.models.question import Question
from app.models.domain import Domain
from app.models.difficulty import Difficulty
from sqlalchemy import func
from app.models.dashboard import Dashboard


class InterviewService:

    @staticmethod
    def start_interview(
    db: Session,
    user_id: int,
    interview: InterviewCreate
):

        db_interview = InterviewSession(

        user_id=user_id,

        domain_id=interview.domain_id,

        difficulty_id=interview.difficulty_id,

        interview_type_id=interview.interview_type_id,

        duration=interview.duration,

        status="In Progress",

        score=0,

        started_at=datetime.utcnow()

    )

        db.add(db_interview)

        db.commit()

        db.refresh(db_interview)


    # Generate AI Questions
        domain = db.query(Domain).filter(Domain.id == interview.domain_id).first()
        difficulty = db.query(Difficulty).filter(Difficulty.id == interview.difficulty_id).first()

        questions = GeminiService.generate_questions(

        domain=domain.name,

        difficulty=difficulty.level,

        number_of_questions=10

    )


        for q in questions:

            question = Question(

            interview_id=db_interview.id,

            question_text=q["question"],

            question_type=q["type"],

            difficulty=q["difficulty"],

            generated_by_ai=True

        )

            db.add(question)

        db.commit()

        db.refresh(db_interview)

        return db_interview

    @staticmethod
    def get_interview(
        db: Session,
        interview_id: int
    ):

        return (

            db.query(InterviewSession)

            .filter(
                InterviewSession.id == interview_id
            )

            .first()

        )


    @staticmethod
    def update_interview(
        db: Session,
        interview_id: int,
        interview: InterviewUpdate
    ):

        db_interview = (

            db.query(InterviewSession)

            .filter(
                InterviewSession.id == interview_id
            )

            .first()

        )

        if not db_interview:

            return None

        update_data = interview.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():

            setattr(
                db_interview,
                key,
                value
            )

        db.commit()

        db.refresh(db_interview)

        return db_interview


    @staticmethod
    def finish_interview(
    db: Session,
    interview_id: int,
    score: float
):

        db_interview = (
        db.query(InterviewSession)
        .filter(InterviewSession.id == interview_id)
        .first()
    )

        if not db_interview:
            return None

        db_interview.score = score
        db_interview.status = "Completed"
        db_interview.ended_at = datetime.utcnow()

        db.commit()
        db.refresh(db_interview)

    # Dashboard update starts here
        dashboard = (
        db.query(Dashboard)
        .filter(Dashboard.user_id == db_interview.user_id)
        .first()
    )

        if dashboard:
            interviews = (
            db.query(InterviewSession)
            .filter(
                InterviewSession.user_id == db_interview.user_id,
                InterviewSession.status == "Completed"
            )
            .all()
        )

            dashboard.total_interviews = len(interviews)

            if interviews:
                dashboard.average_score = (
                sum(i.score for i in interviews) / len(interviews)
            )

            db.commit()

        return db_interview

    @staticmethod
    def delete_interview(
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

        if not interview:

            return False

        db.delete(interview)

        db.commit()

        return True
    @staticmethod
    def create_session(
    db: Session,
    user_id: int,
    domain_id: int,
    difficulty_id: int,
    interview_type_id: int,
    duration: int
):

        interview = InterviewSession(
        user_id=user_id,
        domain_id=domain_id,
        difficulty_id=difficulty_id,
        interview_type_id=interview_type_id,
        duration=duration,
        status="In Progress",
        score=0,
        started_at=datetime.utcnow()
    )

        db.add(interview)
        db.commit()
        db.refresh(interview)

        return interview