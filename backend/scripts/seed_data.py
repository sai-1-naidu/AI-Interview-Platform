import os
import sys

sys.path.append(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)
import random
from datetime import datetime, timedelta

from app.database.database import SessionLocal
from app.models.dashboard import Dashboard
from app.models.profile import Profile
from app.models.resume import Resume

from app.models.interview import InterviewSession
from app.models.question import Question
from app.models.answer import Answer
from app.models.feedback import Feedback


db = SessionLocal()

TECH_QUESTIONS = [
    "Explain OOP.",
    "What is Python?",
    "Difference between List and Tuple?",
    "What is FastAPI?",
    "Explain JWT.",
    "What is SQL?",
    "Explain React Hooks.",
    "What is Docker?",
    "Explain REST API.",
    "Difference between Thread and Process."
]

for interview_no in range(50):

    interview = InterviewSession(

        user_id=1,

        domain_id=random.randint(1,3),

        difficulty_id=random.randint(1,3),

        interview_type_id=1,

        duration=30,

        score=random.randint(55,100),

        status="Completed",

        created_at=datetime.now()-timedelta(days=random.randint(0,180))

    )

    db.add(interview)

    db.commit()

    db.refresh(interview)

    for i in range(10):

        question = Question(
    interview_id=interview.id,
    question_text=random.choice(TECH_QUESTIONS),
    question_type="Technical",
    difficulty=random.choice([
        "Easy",
        "Medium",
        "Hard"
    ]),
    expected_answer="Sample expected answer",
    generated_by_ai=True
)
        db.add(question)

        db.commit()

        db.refresh(question)

        answer = Answer(

            question_id=question.id,

            transcript="Sample answer generated for testing analytics."

        )

        db.add(answer)

        db.commit()

        db.refresh(answer)

        feedback = Feedback(

            answer_id=answer.id,

            technical_score=random.randint(60,100),

            communication_score=random.randint(60,100),

            confidence_score=random.randint(60,100),

            grammar_score=random.randint(60,100),

            overall_score=random.randint(60,100),

            strengths="Good technical knowledge.",

            weaknesses="Needs more confidence.",

            ai_feedback="Overall good performance."

        )

        db.add(feedback)

        db.commit()

print("✅ 50 Interviews Generated Successfully")

db.close()